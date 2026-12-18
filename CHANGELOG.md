# Changelog — `skills-for-agents`

All notable releases of `skills-for-agents` are documented in this file.

---

## [2.0.1] — 2026-12-18

### Fixed (`meeting-master` `v1.0.1`)
- Preserved `#` / `##` / `###` Markdown headings verbatim in `meeting-master/scripts/prep_transcript.py` on `.md` transcripts and Markdown stdin inputs (instead of dropping `#`-prefixed lines).
- Excluded leading YAML frontmatter blocks (`---` ... `---`) from spoken `L###` turns and word counts while keeping body `---` horizontal rules intact.
- Fixed `meeting-master/scripts/verify_suite.py` so colons inside preserved Markdown headings (e.g., `### Topic 1: Pricing`) do not trigger false speaker-mismatch failures during verbatim quote verification.
- Added optional `recommended_state_max_ratio` / `small_transcript_hint` fields in `prep_transcript.py` JSON output for short transcripts (`<2,000` words).

### Added
- Added root [`CHANGELOG.md`](CHANGELOG.md) and [`meeting-master/CHANGELOG.md`](meeting-master/CHANGELOG.md).

---

## [2.0.0] — 2026-12-18 *(Major Release — Two-Engine Architecture & Rename to `meeting-master`)*

### Changed (Breaking)
- **Renamed `meeting-state-compiler` → `meeting-master` (`v1.0.0`):** Replaced the legacy `meeting-state-compiler/` folder with `meeting-master/` (historical tags `v1.1.0` and `meeting-state-compiler-v1.0.0`–`v2.0.1` remain immutable in git history).
- **Two-Engine Narrative-First Architecture (Agent Cognitive Freedom Standard):**
  - Decoupled human narrative synthesis (**Engine 1:** uncompressed `.master.md` + dynamically scaled, quote-enriched `.summary.md`, loaded first with zero compiler rules in context) from deterministic machine compilation (**Engine 2:** `≤25%` `.state.md` with 13 categories, 7-block agent handoff, proportional sub-budgets, and 5-Signal Catch-and-Backfill).
  - Replaced `verify_compilation.py` with boundary-only `verify_suite.py` supporting `--only human`, `--only state`, and full 3-artifact verification without policing human prose headings.
  - Full details in [`meeting-master/CHANGELOG.md`](meeting-master/CHANGELOG.md).
