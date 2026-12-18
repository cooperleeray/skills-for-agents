#!/usr/bin/env python3
"""
Deterministic post-flight verifier for meeting-state-compiler (v2.0.0).
Validates Artifact 1 (.state.md) standalone, or the full 3-artifact suite
(.state.md + --master .master.md + --summary .summary.md).
Zero external dependencies (Python 3.9+ stdlib only).
Exits 0 on PASS, 1 on FAIL, 2 on input error.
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

MASTER_HEADINGS = {
    "m1_attendees": r"##\s*1\.\s*Attendees",
    "m2_thruline_goals": r"##\s*2\.\s*Meeting Thru-Line",
    "m3_takeaways": r"##\s*3\.\s*Key Takeaways",
    "m4_topics": r"##\s*4\.\s*Major Topics",
    "m5_decisions": r"##\s*5\.\s*Decisions",
    "m6_actions": r"##\s*6\.\s*Action Plan",
    "m7_risks": r"##\s*7\.\s*Risks",
    "m8_data": r"##\s*8\.\s*Hard Data",
    "m9_appendix": r"##\s*9\.\s*State Delta",
}

SUMMARY_HEADINGS = {
    "s_bottom_line": r"##\s*Bottom Line",
    "s_takeaways": r"##\s*Key Takeaways",
    "s_topics": r"##\s*Major Topics",
    "s_decisions": r"##\s*Decisions",
    "s_actions": r"##\s*Action Items",
    "s_risks": r"##\s*Top Risks",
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


def extract_quotes(output_text: str, include_blockquotes: bool = False) -> tuple[list[dict], list[str]]:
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

    # Master blockquotes: > "exact quote" — Speaker (L###)  or  > "exact quote" - Speaker (L###)
    if include_blockquotes:
        pbq = re.compile(r'^\s*>\s*"([^"\n]+)"\s*(?:—|--|-)\s*([^(\n]{2,40}?)\s*\((L\d{2,})\)', re.MULTILINE)
        for m in pbq.finditer(output_text):
            q, spk, loc = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            if (loc, q) not in seen and len(q) >= 4:
                seen.add((loc, q))
                quotes.append({"type": "blockquote", "speaker": spk, "loc": loc, "quote": q})

    # Detect quoteless citations like (Speaker, L022) or [Speaker | L022]
    p_bad = re.compile(r'\[([A-Za-z][^\[\]\|"]{1,30})\|\s*(L\d{2,})\s*\]|\(([A-Za-z][^(),":\n]{1,30}),\s*(L\d{2,})\)')
    quoteless = [m.group(0) for m in p_bad.finditer(output_text)]
    return quotes, quoteless


def validate_quotes(quotes: list[dict], tx_text: str, lines_map: dict[str, str]) -> tuple[list[dict], float, float]:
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
                spk_tokens = [t.lower() for t in re.findall(r"[A-Za-z]+", spk) if len(t) > 1]
                after_prefix = re.sub(r"^L\d+\s*(?:\[\d{1,3}:\d{2}(?::\d{2})?\])?\s*", "", line_str)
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
    return quote_failures, quote_pct, line_pct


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
        chunks = re.split(r"[\n;]", m146.group(0))
        for ch in chunks:
            if re.search(r"\bReady\b", ch, re.IGNORECASE) and not re.search(r"\bBlocked\b", ch, re.IGNORECASE):
                ids_in_chunk = set(re.findall(r"\b(?:A|Q|U|R|D)\d+\b", ch))
                overlap = sorted(ids_in_chunk & blocked_pool)
                if overlap:
                    contradictions.append({"clause": ch.strip()[:140], "conflicting_ids": overlap})

    return {"contradictions": contradictions, "pass": len(contradictions) == 0}


def check_defect_coverage(transcript_text: str, output_text: str, section_regex: str | None = None) -> dict:
    src_defects = [m.group(0) for m in DEFECT_PATTERN.finditer(transcript_text)]
    if not src_defects:
        return {"source_defect_count": 0, "pass": True, "issue": None}
    scope = output_text
    if section_regex:
        m = re.search(section_regex, output_text, re.DOTALL | re.IGNORECASE)
        scope = m.group(0) if m else ""
    denies = bool(re.search(r"\b(?:zero|no|none)\b.{0,30}\b(?:defect|inaudible|crosstalk|audio)\b", scope, re.IGNORECASE))
    mentions = bool(re.search(r"inaudible|crosstalk|muffled|unclear|clipped|cut out", scope, re.IGNORECASE))
    ok = mentions and not denies
    return {
        "source_defect_count": len(src_defects),
        "mentioned": mentions,
        "false_denial": denies,
        "pass": ok,
        "issue": None if ok else "Source transcript contains [inaudible]/[crosstalk] markers not honestly flagged",
    }


def extract_defined_ids(state_text: str) -> dict[str, set[str]]:
    """Extract canonical entity IDs defined in their respective sections of Artifact 1 (.state.md)."""
    def section_ids(section_pat: str, next_pat: str, id_pat: str) -> set[str]:
        m = re.search(section_pat + r".*?(?=" + next_pat + r"|\Z)", state_text, re.DOTALL | re.IGNORECASE)
        if not m:
            return set()
        # Match bullet/line-leading definitions (e.g., "- **Q1**", "**T1**", "`GR1`") to avoid fiscal quarters like Q4 in prose
        found = set(re.findall(r"(?:^|\n)\s*(?:[-*]\s*)?(?:\*\*`?|`)" + f"({id_pat})" + r"(?:`?\*\*|`|\b)", m.group(0)))
        if not found:
            found = set(re.findall(r"(?:^|\n)\s*(?:[-*]\s*)?" + f"({id_pat})" + r"\b", m.group(0)))
        return found

    return {
        "topics": section_ids(r"4\.\s*Signal-Ranked Topics", r"\n#{2,4}\s*(?:PART B|5\.)", r"T\d+"),
        "decisions": section_ids(r"5\.\s*Decisions Made", r"\n#{2,4}\s*6\.", r"D\d+"),
        "actions": section_ids(r"7\.\s*Exceptional Action Items", r"\n#{2,4}\s*8\.", r"A\d+"),
        "risks": section_ids(r"9\.\s*Risks,\s*Blockers", r"\n#{2,4}\s*10\.", r"R\d+"),
        "tensions": section_ids(r"10\.\s*Unresolved Tensions", r"\n#{2,4}\s*11\.", r"U\d+"),
        "questions": section_ids(r"11\.\s*Open Questions", r"\n#{2,4}\s*12\.", r"Q\d+"),
        "guardrails": set(re.findall(r"\b(GR\d+)\b", re.search(r"14\.5\s*Unstated Constraints.*?(?=14\.6|\n#{2,4}|\Z)", state_text, re.DOTALL | re.IGNORECASE).group(0)))
        if re.search(r"14\.5\s*Unstated Constraints", state_text, re.IGNORECASE)
        else set(),
    }


def verify_state(tx_text: str, state_text: str, max_ratio: float) -> dict:
    src_words = count_words(tx_text)
    out_words = count_words(state_text)
    lex_words = count_lexical_words(state_text)
    comp_pct = round((out_words / src_words) * 100.0, 2) if src_words else 0.0
    lex_pct = round((lex_words / src_words) * 100.0, 2) if src_words else 0.0

    lines_map = load_transcript_lines(tx_text)
    quotes, quoteless = extract_quotes(state_text, include_blockquotes=False)
    quote_failures, quote_pct, line_pct = validate_quotes(quotes, tx_text, lines_map)

    missing_headings = [k for k, pat in REQUIRED_HEADINGS.items() if not re.search(pat, state_text, re.IGNORECASE)]
    p0 = re.search(r"(PHASE 0.*?)(?=\n#{2,4}\s*PART A|\Z)", state_text, re.DOTALL | re.IGNORECASE)
    p0_premature = bool(p0 and re.search(r"\b(?:PASS|FAIL)\b", p0.group(1)))
    exemplar_leaks = [s for s in EXEMPLAR_SENTINELS if s.lower() in state_text.lower() and s.lower() not in tx_text.lower()]

    cram = check_cramming(state_text)
    handoff = check_handoff_consistency(state_text)
    defects = check_defect_coverage(tx_text, state_text, r"14\.7\s*Confidence.*?(?=\n#{2,4}\s*FINAL GATE|\Z)")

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

    return {
        "overall_pass": all(checks.values()),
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


def verify_master(tx_text: str, state_text: str, master_text: str, state_filename: str) -> dict:
    lines_map = load_transcript_lines(tx_text)
    quotes, _ = extract_quotes(master_text, include_blockquotes=True)
    quote_failures, quote_pct, line_pct = validate_quotes(quotes, tx_text, lines_map)

    missing_headings = [k for k, pat in MASTER_HEADINGS.items() if not re.search(pat, master_text, re.IGNORECASE)]
    links_state = state_filename in master_text or ".state.md" in master_text

    defined = extract_defined_ids(state_text)
    missing_ids: list[str] = []
    for group in ("topics", "decisions", "actions", "risks", "tensions", "questions", "guardrails"):
        for cid in sorted(defined[group]):
            if not re.search(rf"\b{re.escape(cid)}\b", master_text):
                missing_ids.append(cid)

    state_has_unspec = "[UNSPECIFIED]" in state_text
    master_preserves_unspec = (not state_has_unspec) or ("[UNSPECIFIED]" in master_text)
    defects = check_defect_coverage(tx_text, master_text, r"##\s*9\.\s*State Delta.*\Z")
    exemplar_leaks = [s for s in EXEMPLAR_SENTINELS if s.lower() in master_text.lower() and s.lower() not in tx_text.lower()]

    master_words = count_words(master_text)
    checks = {
        "master_headings_complete": len(missing_headings) == 0,
        "master_links_state": links_state,
        "master_quotes_minimum_pass": len(quotes) >= 3,
        "master_quotes_verbatim_100pct": len(quote_failures) == 0 and len(quotes) >= 3,
        "master_canonical_id_parity": len(missing_ids) == 0,
        "master_unspecified_preserved": master_preserves_unspec,
        "master_defect_coverage": defects["pass"],
        "master_zero_exemplar_bleed": len(exemplar_leaks) == 0,
    }
    return {
        "pass": all(checks.values()),
        "checks": checks,
        "metrics": {
            "master_words": master_words,
            "quotes_extracted": len(quotes),
            "quote_grounding_pct": quote_pct,
            "exact_line_and_speaker_pct": line_pct,
            "headings_present": f"{len(MASTER_HEADINGS) - len(missing_headings)}/{len(MASTER_HEADINGS)}",
        },
        "failures": {
            "missing_headings": missing_headings,
            "missing_canonical_ids": missing_ids,
            "quote_failures": quote_failures[:15],
            "defect_issue": defects["issue"],
            "exemplar_leaks": exemplar_leaks,
        },
    }


def verify_summary(
    tx_text: str,
    state_text: str,
    summary_text: str,
    state_filename: str,
    master_text: str | None,
    master_filename: str | None,
    summary_max_words: int,
) -> dict:
    missing_headings = [k for k, pat in SUMMARY_HEADINGS.items() if not re.search(pat, summary_text, re.IGNORECASE)]
    links_state = state_filename in summary_text or ".state.md" in summary_text
    links_master = (master_filename is None) or (master_filename in summary_text or ".master.md" in summary_text)

    defined = extract_defined_ids(state_text)
    missing_topics = sorted(cid for cid in defined["topics"] if not re.search(rf"\b{re.escape(cid)}\b", summary_text))
    missing_guardrails = sorted(cid for cid in defined["guardrails"] if not re.search(rf"\b{re.escape(cid)}\b", summary_text))

    summary_words = count_words(summary_text)
    master_words = count_words(master_text) if master_text else None
    ratio_vs_master = round((summary_words / master_words) * 100.0, 2) if master_words else None
    compression_ok = summary_words <= summary_max_words and (master_words is None or summary_words <= master_words * 0.55)

    state_has_unspec = "[UNSPECIFIED]" in state_text
    summary_preserves_unspec = (not state_has_unspec) or ("[UNSPECIFIED]" in summary_text)
    exemplar_leaks = [s for s in EXEMPLAR_SENTINELS if s.lower() in summary_text.lower() and s.lower() not in tx_text.lower()]

    checks = {
        "summary_headings_complete": len(missing_headings) == 0,
        "summary_links_companions": links_state and links_master,
        "summary_topic_parity": len(missing_topics) == 0,
        "summary_guardrail_parity": len(missing_guardrails) == 0,
        "summary_compression_pass": compression_ok,
        "summary_unspecified_preserved": summary_preserves_unspec,
        "summary_zero_exemplar_bleed": len(exemplar_leaks) == 0,
    }
    return {
        "pass": all(checks.values()),
        "checks": checks,
        "metrics": {
            "summary_words": summary_words,
            "summary_max_words": summary_max_words,
            "summary_vs_master_pct": ratio_vs_master,
            "headings_present": f"{len(SUMMARY_HEADINGS) - len(missing_headings)}/{len(SUMMARY_HEADINGS)}",
        },
        "failures": {
            "missing_headings": missing_headings,
            "missing_topics": missing_topics,
            "missing_guardrails": missing_guardrails,
            "exemplar_leaks": exemplar_leaks,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic verifier for Meeting State-Compiler (1-file or 3-artifact suite).")
    parser.add_argument("transcript", help="Path to lined transcript file")
    parser.add_argument("output", help="Path to compiled state output (.state.md)")
    parser.add_argument("--master", help="Optional path to Master Meeting Document (.master.md)")
    parser.add_argument("--summary", help="Optional path to High-Level Meeting Summary (.summary.md)")
    parser.add_argument("--max-ratio", type=float, default=25.0, help="Hard raw wc -w compression ceiling %% for .state.md (default: 25.0)")
    parser.add_argument("--summary-max-words", type=int, default=650, help="Hard word ceiling for .summary.md (default: 650)")
    args = parser.parse_args()

    tx_path = Path(args.transcript).expanduser().resolve()
    state_path = Path(args.output).expanduser().resolve()
    if not tx_path.is_file():
        print(json.dumps({"error": f"Transcript file not found: {tx_path}"}), file=sys.stderr)
        return 2
    if not state_path.is_file():
        print(json.dumps({"error": f"Compiled state file not found: {state_path}"}), file=sys.stderr)
        return 2

    tx_text = tx_path.read_text(encoding="utf-8", errors="replace").lstrip("\ufeff")
    state_text = state_path.read_text(encoding="utf-8", errors="replace")

    res = verify_state(tx_text, state_text, args.max_ratio)

    master_text = None
    master_name = None
    if args.master:
        mp = Path(args.master).expanduser().resolve()
        if not mp.is_file():
            print(json.dumps({"error": f"Master document file not found: {mp}"}), file=sys.stderr)
            return 2
        master_text = mp.read_text(encoding="utf-8", errors="replace")
        master_name = mp.name
        m_res = verify_master(tx_text, state_text, master_text, state_path.name)
        res["master"] = m_res
        res["overall_pass"] = res["overall_pass"] and m_res["pass"]

    if args.summary:
        sp = Path(args.summary).expanduser().resolve()
        if not sp.is_file():
            print(json.dumps({"error": f"Summary file not found: {sp}"}), file=sys.stderr)
            return 2
        summary_text = sp.read_text(encoding="utf-8", errors="replace")
        s_res = verify_summary(tx_text, state_text, summary_text, state_path.name, master_text, master_name, args.summary_max_words)
        res["summary"] = s_res
        res["overall_pass"] = res["overall_pass"] and s_res["pass"]

    print(json.dumps(res, indent=2))
    return 0 if res["overall_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
