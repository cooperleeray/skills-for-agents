#!/usr/bin/env python3
"""
Deterministic post-flight verifier for meeting-state-compiler outputs.
Zero external dependencies (Python 3.9+ stdlib only). Exits 0 on PASS, 1 on FAIL, 2 on input error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFECT_PATTERN = re.compile(r"\[(inaudible|crosstalk|muffled|unclear|unintelligible)[^\]]*\]", re.IGNORECASE)
EXEMPLAR_SENTINELS = [
    "ERR_SCAN_9",
    "freight broker",
    "depot cutover",
    "bond clearance takes fourteen days",
    "update the barcode SOP",
]

REQUIRED_HEADINGS = {
    "phase_0": r"PHASE 0",
    "cat_1_identity": r"1\.\s*Meeting Identity",
    "cat_2_goals": r"2\.\s*Broader Meeting Goals",
    "cat_3_takeaways": r"3\.\s*Key Takeaways",
    "cat_4_topics": r"4\.\s*Signal-Ranked Topics",
    "cat_5_decisions": r"5\.\s*Decisions Made",
    "cat_6_rejected": r"6\.\s*Rejected Alternatives",
    "cat_7_actions": r"7\.\s*Exceptional Action Items",
    "cat_8_implicit": r"8\.\s*Implicit Commitments",
    "cat_9_risks": r"9\.\s*Risks,\s*Blockers",
    "cat_10_tensions": r"10\.\s*Unresolved Tensions",
    "cat_11_questions": r"11\.\s*Open Questions",
    "cat_12_data": r"12\.\s*Hard Data",
    "cat_13_noise": r"13\.\s*Discarded Noise Log",
    "handoff_14_1": r"14\.1\s*Delta Summary",
    "handoff_14_2": r"14\.2\s*Machine-Readable Dependency Graph",
    "handoff_14_3": r"14\.3\s*Ambiguity",
    "handoff_14_4": r"14\.4\s*Authority",
    "handoff_14_5": r"14\.5\s*Unstated Constraints",
    "handoff_14_6": r"14\.6\s*Next-Step Triggers",
    "handoff_14_7": r"14\.7\s*Confidence",
    "final_gate": r"FINAL GATE",
}


def count_words(text: str) -> int:
    return len(re.findall(r"\S+", text))


def count_lexical_words(text: str) -> int:
    return len([w for w in re.findall(r"\S+", text) if not re.fullmatch(r"[#\-*|>]+", w)])


def load_transcript_lines(text: str) -> dict[str, str]:
    lines = {}
    for raw in text.splitlines():
        m = re.match(r"^(L\d+)\b", raw.strip())
        if m:
            lines[m.group(1)] = raw
    return lines


def extract_quotes(output_text: str) -> tuple[list[dict], list[str]]:
    quotes = []
    seen = set()

    # (Speaker, L###: "quote") or (Speaker, MM:SS: "quote")
    p0 = re.compile(r'\(([^(),"\n]{2,40}),\s*(L\d{2,}|[0-9]{1,3}:[0-9]{2}):\s*"([^"\n]+)"\)')
    for m in p0.finditer(output_text):
        spk, loc, q = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        if (loc, q) not in seen and len(q) >= 4:
            seen.add((loc, q))
            quotes.append({"type": "provenance", "speaker": spk, "loc": loc, "quote": q})

    # [Speaker | L### | "quote"]
    p1 = re.compile(r'\[([^\[\]\|]+)\|([^\[\]\|]+)\|\s*"([^"\[\]\n]+)"\s*\]')
    for m in p1.finditer(output_text):
        spk, loc, q = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        if (loc, q) not in seen and len(q) >= 4:
            seen.add((loc, q))
            quotes.append({"type": "provenance", "speaker": spk, "loc": loc, "quote": q})

    # [INFERRED FROM "quote"]
    p2 = re.compile(r'\[INFERRED FROM\s+"([^"\[\]\n]+)"\]', re.IGNORECASE)
    for m in p2.finditer(output_text):
        q = m.group(1).strip()
        if ("INFERRED", q) not in seen and len(q) >= 4:
            seen.add(("INFERRED", q))
            quotes.append({"type": "inferred", "speaker": "", "loc": "", "quote": q})

    # Detect quoteless citations like (Speaker, L022) or [Speaker | L022]
    p_bad = re.compile(r'\[([A-Za-z][^\[\]\|"]{1,30})\|\s*(L\d{2,})\s*\]|\(([A-Za-z][^(),":\n]{1,30}),\s*(L\d{2,})\)')
    quoteless = [m.group(0) for m in p_bad.finditer(output_text)]
    return quotes, quoteless


def check_cramming(output_text: str) -> dict:
    no_space_parens = len(re.findall(r"[A-Za-z0-9]\([A-Za-z0-9]", output_text))
    cleaned = re.sub(r"`[^`]+`", "", output_text)
    mega_hyphens = re.findall(r"\b[A-Za-z0-9$%]+(?:-[A-Za-z0-9$%]+){3,}\b", cleaned)
    return {
        "no_space_before_paren_count": no_space_parens,
        "mega_hyphen_glues": mega_hyphens[:10],
        "pass": no_space_parens <= 15 and len(mega_hyphens) <= 3,
    }


def check_handoff_consistency(output_text: str) -> dict:
    """Flag Ready Now items in 14.6 that reference IDs queued in 14.3 or unowned in Sec 7."""
    m143 = re.search(r"14\.3\s*Ambiguity.*?(?=14\.4|\n#{2,4}|\Z)", output_text, re.DOTALL | re.IGNORECASE)
    m146 = re.search(r"14\.6\s*Next-Step Triggers.*?(?=14\.7|\n#{2,4}|\Z)", output_text, re.DOTALL | re.IGNORECASE)
    m7 = re.search(r"7\.\s*Exceptional Action Items.*?(?=\n#{2,4}\s*8\.|\Z)", output_text, re.DOTALL | re.IGNORECASE)

    queued_ids = set(re.findall(r"\b(?:A|Q|U|R|D)\d+\b", m143.group(0))) if m143 else set()
    unowned_actions = set()
    if m7:
        for ln in m7.group(0).splitlines():
            if "[UNSPECIFIED]" in ln:
                for aid in re.findall(r"\bA\d+\b", ln):
                    unowned_actions.add(aid)

    blocked_pool = queued_ids | unowned_actions
    contradictions = []
    if m146:
        # Check each clause/line containing "Ready"
        chunks = re.split(r"[\n;]", m146.group(0))
        for ch in chunks:
            if re.search(r"\bReady\b", ch, re.IGNORECASE) and not re.search(r"\bBlocked\b", ch, re.IGNORECASE):
                ids_in_chunk = set(re.findall(r"\b(?:A|Q|U|R|D)\d+\b", ch))
                overlap = sorted(ids_in_chunk & blocked_pool)
                if overlap:
                    contradictions.append({"clause": ch.strip()[:140], "conflicting_ids": overlap})

    return {"contradictions": contradictions, "pass": len(contradictions) == 0}


def check_defect_coverage(transcript_text: str, output_text: str) -> dict:
    src_defects = [m.group(0) for m in DEFECT_PATTERN.finditer(transcript_text)]
    if not src_defects:
        return {"source_defect_count": 0, "pass": True, "issue": None}
    m147 = re.search(r"14\.7\s*Confidence.*?(?=\n#{2,4}\s*FINAL GATE|\Z)", output_text, re.DOTALL | re.IGNORECASE)
    sec147 = m147.group(0) if m147 else ""
    denies = bool(re.search(r"\b(?:zero|no|none)\b.{0,30}\b(?:defect|inaudible|crosstalk|audio)\b", sec147, re.IGNORECASE))
    mentions = bool(re.search(r"inaudible|crosstalk|muffled|unclear|clipped|cut out", sec147, re.IGNORECASE))
    ok = mentions and not denies
    return {
        "source_defect_count": len(src_defects),
        "mentioned_in_14_7": mentions,
        "false_denial_in_14_7": denies,
        "pass": ok,
        "issue": None if ok else "Source transcript contains [inaudible]/[crosstalk] markers not honestly flagged in 14.7",
    }


def verify(transcript_path: Path, output_path: Path, max_ratio: float) -> dict:
    tx_text = transcript_path.read_text(encoding="utf-8", errors="replace")
    out_text = output_path.read_text(encoding="utf-8", errors="replace")

    src_words = count_words(tx_text)
    out_words = count_words(out_text)
    lex_words = count_lexical_words(out_text)
    comp_pct = round((out_words / src_words) * 100.0, 2) if src_words else 0.0
    lex_pct = round((lex_words / src_words) * 100.0, 2) if src_words else 0.0

    lines_map = load_transcript_lines(tx_text)
    quotes, quoteless = extract_quotes(out_text)

    quote_failures = []
    exact_tx = 0
    exact_line = 0
    line_total = 0

    for qobj in quotes:
        q = qobj["quote"]
        loc = qobj["loc"]
        spk = qobj["speaker"]
        if "..." in q or "…" in q:
            quote_failures.append({"issue": "ellipsis_splice", "loc": loc, "quote": q})
            continue
        if r"\$" in q:
            quote_failures.append({"issue": "latex_escaped_dollar", "loc": loc, "quote": q})
            continue

        in_tx = q in tx_text
        if in_tx:
            exact_tx += 1

        lm = re.search(r"\b(L\d+)\b", loc)
        if lm:
            line_total += 1
            lid = lm.group(1)
            line_str = lines_map.get(lid, "")
            if line_str and q in line_str:
                # Verify speaker first or last name appears in speaker label (after L### [MM:SS])
                spk_tokens = [t.lower() for t in re.findall(r"[A-Za-z]+", spk) if len(t) > 1]
                after_prefix = re.sub(r"^L\d+\s*(?:\[\d{1,2}:\d{2}(?::\d{2})?\])?\s*", "", line_str)
                header_part = after_prefix.split(":", 1)[0].lower() if ":" in after_prefix else ""
                if spk_tokens and header_part and not any(t in header_part for t in spk_tokens):
                    quote_failures.append({"issue": "wrong_speaker_on_line", "loc": lid, "cited_speaker": spk, "quote": q})
                else:
                    exact_line += 1
            elif in_tx:
                quote_failures.append({"issue": "wrong_line_number", "loc": lid, "quote": q})
            else:
                quote_failures.append({"issue": "not_verbatim_substring", "loc": lid, "quote": q})
        else:
            if not in_tx:
                quote_failures.append({"issue": "not_verbatim_substring", "loc": loc, "quote": q})

    quote_pct = round((exact_tx / len(quotes)) * 100.0, 2) if quotes else 0.0
    line_pct = round((exact_line / line_total) * 100.0, 2) if line_total else 100.0

    # Headings check
    missing_headings = [k for k, pat in REQUIRED_HEADINGS.items() if not re.search(pat, out_text, re.IGNORECASE)]

    # Phase 0 premature PASS check
    p0 = re.search(r"(PHASE 0.*?)(?=\n#{2,4}\s*PART A|\Z)", out_text, re.DOTALL | re.IGNORECASE)
    p0_premature = bool(p0 and re.search(r"\b(?:PASS|FAIL)\b", p0.group(1)))

    # Exemplar bleed check
    exemplar_leaks = [s for s in EXEMPLAR_SENTINELS if s.lower() in out_text.lower() and s.lower() not in tx_text.lower()]

    cram = check_cramming(out_text)
    handoff = check_handoff_consistency(out_text)
    defects = check_defect_coverage(tx_text, out_text)

    checks = {
        "compression_raw_pass": comp_pct <= max_ratio,
        "quotes_minimum_pass": len(quotes) >= 5,
        "quotes_verbatim_100pct": len(quote_failures) == 0 and len(quotes) >= 5,
        "zero_quoteless_citations": len(quoteless) == 0,
        "schema_headings_complete": len(missing_headings) == 0,
        "phase0_no_premature_verdict": not p0_premature,
        "anti_cramming_pass": cram["pass"],
        "handoff_14_3_vs_14_6_consistent": handoff["pass"],
        "defect_coverage_pass": defects["pass"],
        "zero_exemplar_bleed": len(exemplar_leaks) == 0,
    }
    overall_pass = all(checks.values())

    return {
        "overall_pass": overall_pass,
        "checks": checks,
        "metrics": {
            "source_words": src_words,
            "output_words": out_words,
            "compression_raw_pct": comp_pct,
            "compression_lexical_pct": lex_pct,
            "max_ratio_pct": max_ratio,
            "quotes_extracted": len(quotes),
            "quote_grounding_pct": quote_pct,
            "exact_line_and_speaker_pct": line_pct,
            "quoteless_citations_count": len(quoteless),
            "headings_present": f"{len(REQUIRED_HEADINGS) - len(missing_headings)}/{len(REQUIRED_HEADINGS)}",
        },
        "failures": {
            "missing_headings": missing_headings,
            "quoteless_citations": quoteless[:10],
            "quote_failures": quote_failures[:15],
            "cramming": cram if not cram["pass"] else None,
            "handoff_contradictions": handoff["contradictions"],
            "defect_issue": defects["issue"],
            "exemplar_leaks": exemplar_leaks,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic verifier for Meeting State-Compiler output.")
    parser.add_argument("transcript", help="Path to lined transcript file")
    parser.add_argument("output", help="Path to compiled output markdown file")
    parser.add_argument("--max-ratio", type=float, default=25.0, help="Hard raw wc -w compression ceiling %% (default: 25.0)")
    args = parser.parse_args()

    tx_path = Path(args.transcript).expanduser().resolve()
    out_path = Path(args.output).expanduser().resolve()
    if not tx_path.is_file():
        print(json.dumps({"error": f"Transcript file not found: {tx_path}"}), file=sys.stderr)
        return 2
    if not out_path.is_file():
        print(json.dumps({"error": f"Compiled output file not found: {out_path}"}), file=sys.stderr)
        return 2

    res = verify(tx_path, out_path, args.max_ratio)
    print(json.dumps(res, indent=2))
    return 0 if res["overall_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
