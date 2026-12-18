#!/usr/bin/env python3
"""
Pre-flight transcript normalizer and dynamic budget calculator for meeting-master (v1.0.1).
Zero external dependencies (Python 3.9+ stdlib only). Read-only on source transcripts.
Supports: Markdown (.md/.markdown) with YAML frontmatter & preserved # headings,
already-numbered .txt/.md, WebVTT (.vtt), SubRip (.srt), raw speaker text, or stdin ('-').
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

DEFECT_PATTERN = re.compile(r"\[(inaudible|crosstalk|muffled|unclear|unintelligible)[^\]]*\]", re.IGNORECASE)
LINED_PATTERN = re.compile(r"^L\d{2,}\b")
VTT_TS_PATTERN = re.compile(r"^(\d{1,2}:)?(\d{2}:\d{2})[.,]\d{3}\s*-->\s*")
VTT_VOICE_TAG = re.compile(r"<v\s+([^>]+)>")
HTML_TAG = re.compile(r"<[^>]+>")
MD_HEADING_PATTERN = re.compile(r"^#{1,6}\s+\S")
YAML_LINE_PATTERN = re.compile(r"^(?:[A-Za-z0-9_.-]+\s*:.*|\s+.*|-\s+.*|#.*|\s*)$")


def count_words(text: str) -> int:
    return len(re.findall(r"\S+", text))


def compute_summary_budget(src_words: int) -> tuple[int, str]:
    """Scale Executive Brief lexical-word ceiling smoothly with meeting size (never a rigid 650w wall)."""
    if src_words <= 0:
        return 450, "250-400"
    proportional_cap = round(src_words * 0.35)
    scaled_cap = round(750 + 0.07 * src_words)
    max_words = min(2500, proportional_cap, scaled_cap)
    max_words = max(min(300, src_words), max_words)
    low = max(150, round(max_words * 0.62))
    high = max(low + 50, round(max_words * 0.90))
    return max_words, f"{low}-{high}"


def split_yaml_frontmatter(text: str) -> tuple[str, int]:
    """Strip a leading YAML frontmatter block (--- ... ---) without touching body horizontal rules.

    Returns (body_text, frontmatter_line_count). If no valid leading YAML frontmatter exists,
    returns (text, 0).
    """
    raw_lines = text.splitlines(keepends=True)
    if not raw_lines or raw_lines[0].strip() != "---":
        return text, 0

    for idx in range(1, len(raw_lines)):
        if raw_lines[idx].strip() in ("---", "..."):
            interior = [ln.rstrip("\r\n") for ln in raw_lines[1:idx]]
            if all(YAML_LINE_PATTERN.match(ln) for ln in interior):
                body = "".join(raw_lines[idx + 1 :])
                return body, idx + 1
            return text, 0
    return text, 0


def format_mmss(ts_prefix: str | None, mmss: str) -> str:
    if ts_prefix:
        hours = int(ts_prefix.rstrip(":"))
        mins, secs = map(int, mmss.split(":"))
        total_mins = hours * 60 + mins
        return f"{total_mins:02d}:{secs:02d}"
    return mmss


def detect_format(text: str, suffix: str, is_stdin: bool = False, had_frontmatter: bool = False) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return "empty"
    lined_hits = sum(1 for ln in lines[:30] if LINED_PATTERN.match(ln))
    if lined_hits >= min(3, len(lines)):
        return "lined_txt"
    if suffix == ".vtt" or lines[0].upper().startswith("WEBVTT"):
        return "vtt"
    if suffix == ".srt" or (len(lines) >= 2 and lines[0].isdigit() and VTT_TS_PATTERN.match(lines[1])):
        return "srt"
    if suffix in (".md", ".markdown"):
        return "markdown"
    if is_stdin and (had_frontmatter or any(MD_HEADING_PATTERN.match(ln) for ln in lines[:30])):
        return "markdown"
    return "plain_txt"


def parse_vtt_or_srt(text: str) -> list[tuple[str, str]]:
    """Return list of (mmss, turn_text) with one entry per non-empty caption cue."""
    cues: list[tuple[str, str]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i].strip()
        m = VTT_TS_PATTERN.match(ln)
        if m:
            ts = format_mmss(m.group(1), m.group(2))
            i += 1
            body_parts = []
            while i < len(lines) and lines[i].strip() != "":
                raw = lines[i].strip()
                vm = VTT_VOICE_TAG.search(raw)
                if vm:
                    speaker = vm.group(1).strip()
                    cleaned = HTML_TAG.sub("", raw).strip()
                    if not cleaned.lower().startswith(speaker.lower() + ":"):
                        cleaned = f"{speaker}: {cleaned}"
                    body_parts.append(cleaned)
                else:
                    body_parts.append(HTML_TAG.sub("", raw).strip())
                i += 1
            utterance = " ".join(p for p in body_parts if p).strip()
            if utterance:
                cues.append((ts, utterance))
        else:
            i += 1
    return cues


def normalize_to_lined(text: str, fmt: str) -> str:
    if fmt == "lined_txt":
        return text

    turns: list[tuple[str, str]] = []
    if fmt in ("vtt", "srt"):
        turns = parse_vtt_or_srt(text)
    else:
        preserve_headings = fmt == "markdown"
        for raw in text.splitlines():
            s = raw.strip()
            if not s:
                continue
            if not preserve_headings and s.startswith("#"):
                continue
            ts_m = re.match(r"^\[?(\d{1,2}:\d{2}(?::\d{2})?)\]?\s+(.*)$", s)
            if ts_m:
                raw_ts, rest = ts_m.group(1), ts_m.group(2).strip()
                parts = raw_ts.split(":")
                ts = f"{int(parts[0]) * 60 + int(parts[1]):02d}:{parts[2]}" if len(parts) == 3 else raw_ts
                turns.append((ts, rest))
            else:
                turns.append(("", s))

    pad = max(3, len(str(len(turns))))
    out_lines = []
    for idx, (ts, content) in enumerate(turns, start=1):
        if ts:
            out_lines.append(f"L{idx:0{pad}d} [{ts}] {content}")
        else:
            out_lines.append(f"L{idx:0{pad}d} {content}")
    return "\n".join(out_lines) + "\n"


def scan_defects(lined_text: str) -> list[dict]:
    found = []
    for ln in lined_text.splitlines():
        matches = [m.group(0) for m in DEFECT_PATTERN.finditer(ln)]
        if matches:
            lm = re.match(r"^(L\d+)\b", ln.strip())
            found.append({
                "line": lm.group(1) if lm else "UNKNOWN",
                "markers": matches,
                "excerpt": ln.strip()[:140],
            })
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-flight prep and dynamic budget calculator for meeting-master.")
    parser.add_argument("input", help="Path to transcript (.txt, .md, .vtt, .srt) or '-' for stdin")
    parser.add_argument("--out-normalized", help="Write L###-normalized copy here if input lacks L### prefixes")
    args = parser.parse_args()

    is_stdin = args.input == "-"
    if is_stdin:
        raw_text = sys.stdin.read()
        suffix = ".txt"
        src_label = "<stdin>"
    else:
        src_path = Path(args.input).expanduser().resolve()
        if not src_path.is_file():
            print(json.dumps({"error": f"Input file not found: {src_path}"}), file=sys.stderr)
            return 2
        raw_text = src_path.read_text(encoding="utf-8", errors="replace")
        suffix = src_path.suffix.lower()
        src_label = str(src_path)

    raw_text = raw_text.lstrip("\ufeff")
    body_text, frontmatter_lines = split_yaml_frontmatter(raw_text)
    fmt = detect_format(body_text, suffix, is_stdin=is_stdin, had_frontmatter=frontmatter_lines > 0)
    if fmt == "empty":
        print(json.dumps({"error": "Transcript is empty"}), file=sys.stderr)
        return 2

    lined_text = normalize_to_lined(body_text, fmt)
    written_path = None
    if args.out_normalized and (fmt != "lined_txt" or is_stdin or frontmatter_lines > 0):
        out_path = Path(args.out_normalized).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(lined_text, encoding="utf-8")
        written_path = str(out_path)

    turn_ids = [m.group(1) for ln in lined_text.splitlines() if (m := re.match(r"^(L\d+)\b", ln.strip()))]
    src_words = count_words(lined_text)
    defects = scan_defects(lined_text)
    summary_max_words, summary_target_range = compute_summary_budget(src_words)
    state_target_21 = math.floor(src_words * 0.21)
    state_hard_25 = math.floor(src_words * 0.25)
    small_hint = (
        "Short transcript (<2,000 words): .state.md's 22 required headings add ~250-350w overhead; "
        "consider --max-ratio 35 if needed."
        if src_words < 2000
        else None
    )

    report = {
        "source": src_label,
        "format_detected": fmt,
        "has_line_ids": fmt == "lined_txt",
        "frontmatter_detected": frontmatter_lines > 0,
        "frontmatter_lines": frontmatter_lines,
        "normalized_written": written_path,
        "compile_target_path": written_path or src_label,
        "turn_count": len(turn_ids),
        "last_turn_id": turn_ids[-1] if turn_ids else None,
        "source_words": src_words,
        "master_policy": "uncompressed",
        "summary_target_range": summary_target_range,
        "summary_max_words": summary_max_words,
        "state_target_cap_21pct": state_target_21,
        "state_hard_cap_25pct": state_hard_25,
        "target_cap_21pct": state_target_21,
        "hard_cap_25pct": state_hard_25,
        "recommended_state_max_ratio": 35.0 if src_words < 2000 else 25.0,
        "small_transcript_hint": small_hint,
        "defect_marker_lines": defects,
        "defect_marker_count": sum(len(d["markers"]) for d in defects),
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
