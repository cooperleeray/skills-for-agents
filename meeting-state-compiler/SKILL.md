---
name: meeting-state-compiler
description: >-
  Compile messy meeting transcripts (.txt, .md, .vtt, .srt, or pasted notes) into a
  self-verifying Meeting State & Alignment Artifact (≤25% length, 100% verbatim
  quote grounding, 0% noise leakage, <90-second human scan, and zero-transcript
  downstream agent handoff). Use when turning any meeting transcript into decisions,
  actions, alignment gaps, risks, or agent-ready handoff specs.
license: MIT
compatibility: claude, codex, antigravity, t3-code
metadata:
  version: "1.0.0"
---

# Meeting State-Compiler (`v1.0.0`)

Deterministic, self-verifying **Meeting State-Compiler** engineered for dual audiences:
1. **Human Participants (`<90s` scan):** Instant plain-English clarity on explicit/implicit goals, mid-call reversals, signal-ranked priorities (by true importance, never airtime), silent misalignments, and exact ownership.
2. **Downstream Agents (zero-transcript execution):** Machine-readable dependency graph, ambiguity queue, authority map, passing guardrails, and next-step triggers executable without reopening the raw transcript.

Full compilation schema, scoring rubric, word budgets, and format exemplar: [`references/compiler-spec.md`](references/compiler-spec.md).

---

## Context-Lens & Zero-Pollution Gate

- **Read-only skill directory:** Never write normalized transcripts, compiled outputs, or user/profile data inside this skill folder.
- **Output routing:** Write compiled outputs and any normalized transcript copies strictly inside the caller's active workspace (or `<active-workspace>/profiles/<slug>/runs/<run-id>/` when a profile lens is active) — or return directly in chat when no file output path is requested.
- **Profile isolation:** If invoked bare inside a profile-enabled workspace, confirm lens scope per your workspace's context-lens rule before mounting entity context read-only.

---

## Two Operating Modes

### Mode 1 — Tool-Verified Compilation (Default in CLI & Agentic Surfaces)
Use whenever shell/Python execution is available (Claude Code, Codex, Antigravity, T3 Code — desktop or CLI):

1. **Pre-flight transcript prep** (read-only on source; script paths relative to this skill's directory):
   ```sh
   python3 -B scripts/prep_transcript.py <transcript_path> --out-normalized <scratch_dir>/transcript_lined.txt
   ```
   - Records exact `source_words`, `target_cap_21pct`, `hard_cap_25pct`, and every literal `[inaudible]` / `[crosstalk]` / `[muffled]` / `[unclear]` line before compiling.
   - If the source already has `L###` prefixes, no copy is written; if it is `.vtt`, `.srt`, or unnumbered text, compile against `<scratch_dir>/transcript_lined.txt` so every citation anchors to an exact `L###`.
2. **Compile strictly per [`references/compiler-spec.md`](references/compiler-spec.md)**:
   - Use exact `source_words` and `hard_cap_25pct` from step 1 in **Phase 0**.
   - Enforce all 6 Hard Invariants, the 5-Axis Quantitative Signal-Ranking Rubric (`S = GL+SC+BR+BP+UR`), 5-Signal Sweep (A–E), all 13 Categories, and all 7 Handoff Blocks (`14.1`–`14.7`).
3. **Deterministic post-flight verification** (script path relative to this skill's directory):
   ```sh
   python3 -B scripts/verify_compilation.py <lined_transcript_path> <compiled_output_path>
   ```
   - Verifies exact raw `wc -w ≤ 25.0%`, `100%` exact-line verbatim quote grounding, `0` quoteless citations, `0` space-cramming artifacts, `0` premature Phase 0 `PASS` tokens, `22/22` required headings, literal defect coverage, `14.3`/`14.6` Ready-vs-Blocked consistency, and `0` exemplar-bleed tokens.
4. **Targeted repair (max 1 pass):** If `verify_compilation.py` exits `1`, fix ONLY the reported failing checks and re-run `verify_compilation.py`. If any ceiling still cannot clear cleanly (e.g., an ultra-short dense transcript under 1,500 words), report the exact measured numbers candidly instead of fabricating `PASS`.

### Mode 2 — Text-Only / Copy-Paste Compilation (No Shell Available)
Use when running in a pure chat surface without script execution:
- Load [`references/compiler-spec.md`](references/compiler-spec.md) directly.
- Follow the conservative `output_lines * 10.5` estimator in Final Gate `C7` and emit `[ESTIMATED — verify via wc -w]` explicitly rather than asserting tool-verified word counts.

---

## Core Non-Negotiables (Quick Reference)

1. **State changes, not chronology:** Group by Goal, Signal-Ranked Topic (`S`-score ignoring airtime), and Decision state (`Finalized` / `Tentative-Conditional` / `Reversed Mid-Call` / `Rejected`).
2. **DRY plain-English compression (`≤25%`):** Define each entity once under its canonical ID (`G#`, `T#`, `T#.#`, `D#`, `X#`, `A#`, `IC#`, `R#`, `U#`, `Q#`, `F#`, `GR#`, `NL#`). Never write cryptic bare-ID stubs in Part A or `14.6`, and never hyphen-glue words to game `wc -w`.
3. **100% verbatim 3–6 word provenance:** Every substantive entity cites `(Speaker, L###: "3-6 exact consecutive words")` copied raw from that exact line (never `...`, never `\$`, never dropped backticks, never quoteless `(Speaker, L###)`).
4. **Zero fabricated precision:** Emit `[UNSPECIFIED]` literally for every unstated role, owner, deadline, answerer, mitigation, or DoD; tag every inference `[INFERRED FROM "3-6 exact words"]`.
5. **Deterministic noise filter (`≤1%` leakage):** Strip small talk, audio checks, status theater, circular debates, and bikeshedding from signal sections and log each excluded cluster as one line in Section 13 (`Discarded Noise Log`).

---

## Model-Tier Guidance (Empirical)

- **Frontier reasoning models** achieve `98.9%+` needle recall, `100%` exact-line verbatim quote grounding, `0%` noise leakage, and `PASS` `<90s` human alignment across messy adversarial transcripts (and `≤25.0%` raw `wc -w` via Mode 1 verification).
- **Small / fast non-thinking models** require Mode 1's deterministic `verify_compilation.py` gate to catch verbosity (`43%–59%`), quote drift, and role/owner hallucinations; do not trust zero-tool small-model self-audits.
