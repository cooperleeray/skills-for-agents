---
name: meeting-state-compiler
description: >-
  Turn any messy meeting transcript (.txt, .md, .vtt, .srt, or pasted notes) into a
  verified 3-artifact Meeting Intelligence Suite by default: (1) Compiled State Record
  (.state.md: ≤25% length, 100% verbatim quotes, 13 categories + 7-block agent handoff),
  (2) Master Meeting Document (.master.md: standalone expanded human + agent intake with
  curated verbatim quotes), and (3) High-Level Summary (.summary.md: 45–60s executive
  digest mirroring the exact same topics and IDs). Running /meeting-state-compiler runs
  the entire prep -> compile -> synthesize -> verify -> repair pipeline end to end.
license: MIT
compatibility: claude, codex, antigravity, t3-code
metadata:
  version: "2.0.0"
---

# Meeting State-Compiler (`v2.0.0`)

Turns any raw meeting transcript into a **verified 3-artifact Meeting Intelligence Suite** — generated together by default from one command so humans and downstream agents share a single, zero-drift source of truth:

1. **`<stem>.state.md` — Compiled State Record:** Machine-exact backbone (`≤25%` length, `100%` exact-line 3–6w quotes, all 13 categories + 7-block agent handoff).
2. **`<stem>.master.md` — Master Meeting Document:** Standalone, expanded human-first document organized by thru-lines and state changes (never chronology), with curated high-value verbatim blockquotes — paired with `.state.md` as the complete agent context intake.
3. **`<stem>.summary.md` — High-Level Meeting Summary:** Heavily compressed, 45–60s skimmable executive digest mirroring the exact same thru-lines, major topics (`T1..Tn`), and canonical IDs as `.master.md`.

Canonical specifications:
- Artifact 1 (`.state.md`): [`references/compiler-spec.md`](references/compiler-spec.md)
- Artifacts 2 & 3 (`.master.md` & `.summary.md`): [`references/human-docs-spec.md`](references/human-docs-spec.md)

---

## Default Behavior (5-Step Compile-First Pipeline on Bare `/meeting-state-compiler`)

Invoking `/meeting-state-compiler` (Claude Code, Antigravity, T3 Code Claude backend) or `$meeting-state-compiler` (Codex, T3 Code Codex backend) **automatically runs all 5 steps from start to finish**:

1. **Locate input:**
   - Use the provided file path (`.txt`, `.md`, `.vtt`, `.srt`) or pasted transcript text.
   - If invoked completely bare with no transcript attached, use the transcript already in the current conversation; if none exists, ask once: *"Paste your transcript or provide its file path (`.txt`, `.md`, `.vtt`, `.srt`)."*
2. **Pre-flight prep** *(automatic when shell/Python is available; skipped with `--no-scripts`)*:
   - Run `python3 -B scripts/prep_transcript.py <input> --out-normalized <scratch_path>` (script path relative to this skill's directory).
   - Measures exact `source_words`, computes `21%` target / `25%` hard caps, pre-scans literal `[inaudible]`/`[crosstalk]`/`[muffled]`/`[unclear]` lines, and normalizes `.vtt`/`.srt`/unnumbered text into `L###` lines in a temporary scratch location (never modifying the source transcript or writing inside the skill folder).
3. **Compile Artifact 1 (`<stem>.state.md`) + Verify Core Truth:**
   - Compile strictly per [`references/compiler-spec.md`](references/compiler-spec.md).
   - Run `python3 -B scripts/verify_compilation.py <lined_transcript> <state_path> --max-ratio <N>` (default `25.0`; max 1 targeted repair pass) so the factual backbone is 100% verified **before** writing human-facing documents.
4. **Synthesize Artifacts 2 & 3 (`<stem>.master.md` & `<stem>.summary.md`) Downstream:**
   - Build `<stem>.master.md` strictly from the verified `<stem>.state.md` + exact curated verbatim quotes from the lined transcript per [`references/human-docs-spec.md`](references/human-docs-spec.md). Never introduce ungrounded claims or drop `[UNSPECIFIED]` tags.
   - Distill `<stem>.summary.md` directly from `<stem>.master.md` + `<stem>.state.md`, locking **exact Topic ID & title parity (`T1..Tn`)**, **zero dropped reversals/guardrails/`[UNSPECIFIED]` gaps**, and `<60s` skimmability (`~300–550` words, `≤50%` of `.master.md` and `≤650` words hard ceiling by default).
   - *(If `--only <state|master|summary>` is passed, emit only that artifact — still compiling `.state.md` internally first if `master` or `summary` is requested so grounding holds.)*
5. **Cross-Artifact Suite Verification & Delivery:**
   - Run full-suite verification:
     ```sh
     python3 -B scripts/verify_compilation.py <lined_transcript> <state_path> \
       --master <master_path> --summary <summary_path> --max-ratio <N> --summary-max-words <M>
     ```
   - Verifies all 10 `.state.md` checks **plus** cross-artifact checks on `.master.md` & `.summary.md` (verbatim quote grounding, canonical ID parity across files, `[UNSPECIFIED]` preservation, `T1..Tn` topic parity, summary compression ceiling, companion cross-links, zero exemplar bleed).
   - If exit `1`, execute **at most 1 targeted repair pass** on the flagged failures and re-verify.
   - Deliver a crisp chat receipt showing links to all 3 files, verification PASS/FAIL metrics, and an inline preview of `<stem>.summary.md`.

---

## Where Your 3 Output Files Go (Deterministic Routing)

| How You Invoked It | Default Output Location |
|---|---|
| **Transcript file path** (e.g., `./calls/q3_sync.vtt`) | Saves **`./calls/q3_sync.state.md`**, **`./calls/q3_sync.master.md`**, and **`./calls/q3_sync.summary.md`** + prints `summary.md` & links in chat |
| **Pasted transcript in chat** (inside a workspace) | Saves **`./meeting-outputs/<YYYY-MM-DD>-<meeting-slug>/{state.md,master.md,summary.md}`** + prints `summary.md` & links in chat *(if no active workspace exists, prints all 3 clearly delimited sections in chat)* |
| **`--out-dir <dir>`** (or *"save to `<dir>`"*) | Saves `<dir>/<stem>.state.md`, `<dir>/<stem>.master.md`, `<dir>/<stem>.summary.md` |
| **`--out <path/name.md>`** | Uses parent dir + stem to write `<stem>.state.md`, `<stem>.master.md`, `<stem>.summary.md` |
| **`--chat-only`** (or *"print in chat"*) | Prints the compiled output directly in chat without writing files |
| **Active profile lens** (`for <slug>` in a profile-enabled workspace) | Saves all 3 files inside `<active-workspace>/profiles/<slug>/runs/<run-id>/` |

- **Zero-Pollution Guarantee:** Never write normalized transcripts, temp files, or compiled outputs inside the skill installation directory (`~/.claude/skills`, `~/.agents/skills`, `~/.gemini/config/skills`, or `~/.local/share/agent-skills`). Put temporary normalized copies in `/tmp/` and clean them up when finished.

---

## Supported Options & Flags

All options are optional — a bare invocation runs the full 3-artifact suite with defaults:

| Option | Default | Effect |
|---|---|---|
| `--out-dir <dir>` | Source folder (file) or `./meeting-outputs/<date>-<slug>/` (pasted) | Directory where all 3 markdown files are written |
| `--out <path>` | Derived from input | Explicit base path (`<stem>.state.md`, `<stem>.master.md`, `<stem>.summary.md`) |
| `--only <state\|master\|summary>` | `all` (generates all 3) | Emit only one artifact instead of all 3 |
| `--chat-only` | Off | Print output directly in chat; write no files |
| `--max-ratio <N>` | `25` (`25%`) | Override `.state.md` raw `wc -w` compression ceiling (e.g., `--max-ratio 35` for very short dense calls) |
| `--summary-max-words <N>` | `650` | Override `.summary.md` word-count ceiling |
| `--no-scripts` | Off (Mode 1 verified default) | Pure text-only Mode 2 without Python scripts; marks `C7` `[ESTIMATED — verify via wc -w]` |
| `fresh` / `for <slug>` | Ask 1-line gate only in profile-enabled workspaces | Run with no profile (`fresh`) or mount an entity profile read-only (`for <slug>`) |

---

## Model-Tier Guidance (Empirical)

- **Frontier reasoning models:** `98.9%–100%` needle recall, `100%` exact-line verbatim quote grounding, `0%` noise leakage, `≤25.0%` raw `wc -w` on `.state.md`, and cohesive cross-artifact parity across `.master.md` and `.summary.md`.
- **Small / fast non-thinking models:** Always keep Mode 1 verification enabled (never pass `--no-scripts`) to catch verbosity, quote drift, and cross-file fabrication.
