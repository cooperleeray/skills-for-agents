# Changelog — `meeting-master`

All notable changes to the `meeting-master` skill are documented in this file.

---

## [1.0.1] — 2026-12-18

### Fixed
- **Markdown Heading Preservation (`scripts/prep_transcript.py`):** Stopped stripping `#`, `##`, `###` (and deeper ATX heading) lines on `.md`/`.markdown` transcripts and Markdown stdin inputs. Headings and all Markdown formatting are now preserved verbatim in the `L###`-numbered stream so Engine 1, Engine 2, and `verify_suite.py` see full document titles, dates, and section structure.
- **Leading YAML Frontmatter Exclusion (`scripts/prep_transcript.py`):** Added `split_yaml_frontmatter()` to cleanly exclude leading YAML frontmatter blocks (`---` ... `---`) from spoken `L###` turns, `turn_count`, and `source_words` while leaving horizontal rules (`---`) inside the document body untouched and reporting `frontmatter_detected` / `frontmatter_lines` in JSON output.
- **Markdown Heading Colon Grounding (`scripts/verify_suite.py`):** Prevented `validate_quotes()` from misinterpreting colons inside Markdown headings (e.g., `L004 ### Topic 1: Launch Plan`) as speaker prefixes during verbatim quote verification.

### Added
- **Small-Transcript Budget Telemetry (`scripts/prep_transcript.py`):** Added non-breaking `recommended_state_max_ratio` and `small_transcript_hint` fields to the JSON pre-flight report for short transcripts (`<2,000` words), while keeping `--max-ratio` caller-controlled (default `25.0`).
- **Skill Changelog (`CHANGELOG.md`):** Established versioned changelog tracking for `meeting-master`.

---

## [1.0.0] — 2026-12-18 *(First Major Milestone — Two-Engine Architecture & Rename)*

### Changed (Breaking / Architectural Overhaul)
- **Renamed `meeting-state-compiler` → `meeting-master`:** Superseded `meeting-state-compiler` (`v1.0.0`–`v2.0.1`, preserved in historical git tags) with `meeting-master` (`v1.0.0`) across Claude Code, Codex, Antigravity, and T3 Code (Desktop/IDE & CLI).
- **Separated Two-Engine Progressive Pipeline (Narrative-First + Decoupled State Compiler):** Reversed the old compile-first pipeline (`state.md` → `master.md` → `summary.md`) that dehydrated human prose into terse stubs:
  - **Engine 1 (Pass 1 — Native Narrative Master & Executive Brief):** Loads *only* `references/narrative-master-spec.md` and the raw lined transcript (keeping machine compression rules completely out of context). Authors an **uncompressed Master Meeting Record** (`.master.md`) opening with *The Story of the Meeting*, adaptive multi-paragraph deep-dive chapters, zero inline ID soup, and rich full-thought verbatim blockquotes — then distills a **scaled Executive Meeting Brief** (`.summary.md`) with 2–5 signature verbatim quotes and clean 1-row-per-task action tables.
  - **Engine 2 (Pass 2 — Decoupled Machine State Compiler & 5-Signal Backfill):** Loads `references/state-compiler-spec.md` *after* Pass 1, aligns to `.master.md`'s exact canonical IDs, compiles the `≤25%` machine-exact `.state.md` (all 13 categories + 7-block agent handoff `14.1`–`14.7` with proportional sub-budgets), and runs a 5-Signal Catch-and-Backfill sweep so buried needles are never dropped.
- **Built Under the Agent Cognitive Freedom Standard:** Removed brittle human-prose heading regex policing in `scripts/verify_suite.py` (which replaced `verify_compilation.py`), keeping earned deterministic boundary checks only (`100%` verbatim quotes across all 3 files, canonical ID & topic/guardrail parity, `[UNSPECIFIED]` & audio-defect honesty, zero slash-crammed tables, dynamic lexical summary ceiling up to `2,500` words, `.state.md` `≤25%` & `14.3`/`14.6` consistency, and zero exemplar bleed).
- **Flexible Artifact Selection (`--only`):** Added `--only human` (`.master.md` + `.summary.md`), `--only master`, `--only summary`, and `--only state` alongside the default 3-file suite (`all`).
