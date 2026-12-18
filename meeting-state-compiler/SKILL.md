---
name: meeting-state-compiler
description: >-
  Turn any messy meeting transcript (.txt, .md, .vtt, .srt, or pasted notes) into a
  verified Meeting State Artifact: <90-second human alignment brief, 13-category
  decision/action/risk ledger (≤25% length, 100% verbatim quotes, 0% noise leakage),
  and zero-transcript downstream agent handoff. Running /meeting-state-compiler runs
  the entire prep -> compile -> verify -> repair pipeline end to end.
license: MIT
compatibility: claude, codex, antigravity, t3-code
metadata:
  version: "1.0.1"
---

# Meeting State-Compiler (`v1.0.1`)

Turns a raw meeting transcript into a structured, verified **Meeting State Artifact** — not a chronological prose summary.

Full compilation rules, scoring rubric, section budgets, and format exemplar: [`references/compiler-spec.md`](references/compiler-spec.md).

---

## Default Behavior (What Happens on a Bare `/meeting-state-compiler` Run)

Invoking `/meeting-state-compiler` (Claude Code, Antigravity, T3 Code Claude backend) or `$meeting-state-compiler` (Codex, T3 Code Codex backend) **automatically runs the entire 4-step pipeline from start to finish**:

1. **Locate input:**
   - If the user passed a file path (`.txt`, `.md`, `.vtt`, `.srt`) or pasted transcript text, use it immediately.
   - If invoked completely bare with no transcript attached, use the transcript already in the current conversation; if none exists, ask once: *"Paste your transcript or provide its file path (`.txt`, `.md`, `.vtt`, `.srt`)."*
2. **Pre-flight prep** *(automatic when shell/Python is available; skipped with `--no-scripts`)*:
   - Run `python3 -B scripts/prep_transcript.py <input> --out-normalized <scratch_path>` (script path relative to this skill's directory).
   - Computes exact `source_words`, `21%` target / `25%` hard caps, scans literal `[inaudible]`/`[crosstalk]`/`[muffled]`/`[unclear]` lines, and normalizes `.vtt`/`.srt`/unnumbered text into `L###` lines in a temporary scratch location (never mutating the original transcript and never writing inside the skill folder).
3. **Compile the full 3-part Meeting State Artifact** strictly per [`references/compiler-spec.md`](references/compiler-spec.md):
   - **Part A (`<90s` Human Alignment Brief):** Identity, explicit/implicit goals, mid-call shifts, silent misalignments, takeaways, and topics ranked by true stakes (`S`-score, never airtime).
   - **Part B (13-Category State Ledger):** Finalized vs. Reversed decisions, rejected options, action items (`[UNSPECIFIED]` when unowned), soft promises, risks, unresolved tensions, open questions, hard data/artifacts, and a 1-line Discarded Noise Log.
   - **Part C (Downstream Agent Handoff):** `Before -> After` delta, dependency graph, clarification queue, authority map, passing `"DO NOT"` guardrails, consistency-checked next-step triggers, and audio defect audit flags.
4. **Verify & Auto-Repair** *(automatic when shell/Python is available; skipped with `--no-scripts`)*:
   - Run `python3 -B scripts/verify_compilation.py <lined_transcript> <compiled_output> --max-ratio <N>` (default `25.0`, script path relative to this skill's directory).
   - Checks exact `wc -w ≤ max_ratio`, `100%` exact-line & speaker verbatim quotes, `0` quoteless citations, `0` cramming, `22/22` required headings, defect coverage, `14.3`/`14.6` consistency, and `0` exemplar bleed.
   - If verification exits `1`, execute **at most 1 targeted repair pass** fixing only the reported failures and re-run `verify_compilation.py`. If a physical ceiling still blocks pass (e.g., a very short ultra-dense transcript), report the exact measured numbers candidly.

---

## Where Output Goes (Deterministic Routing)

| How You Invoked It | Default Output Destination |
|---|---|
| **Pasted transcript in chat** (no file path) | Printed **directly in chat** (no file saved) |
| **Transcript file path** (e.g., `./notes/call.vtt`) | Saved next to source as **`<transcript-stem>.state.md`** (e.g., `./notes/call.state.md`), plus a brief link/summary in chat |
| **`--out <path>`** (or *"save to `<path>`"*) | Saved to **that exact path** |
| **`--chat-only`** (or *"print in chat"*) | Printed **directly in chat** without writing a file |
| **Active profile lens** (`for <slug>` in a profile-enabled workspace) | Saved inside `<active-workspace>/profiles/<slug>/runs/<run-id>/` |

- **Zero-Pollution Guarantee:** Never write normalized copies, temp files, or compiled outputs inside the skill installation folder (`~/.claude/skills`, `~/.agents/skills`, `~/.gemini/config/skills`, or `~/.local/share/agent-skills`). Put any temporary normalized transcript in `/tmp/` or the output directory's scratch subfolder and clean it up if unneeded.

---

## Supported Options & Flags

All options are optional — a bare invocation uses the defaults below:

| Option | Default | Effect |
|---|---|---|
| `--out <path>` | Chat (pasted) or `<stem>.state.md` (file) | Write the final compiled artifact to `<path>` |
| `--chat-only` | Off | Print the full compiled artifact in chat; do not create a file |
| `--max-ratio <N>` | `25` (`25%`) | Override the raw `wc -w` compression ceiling (useful for short <1,500-word dense calls, e.g., `--max-ratio 35`) |
| `--no-scripts` | Off (Mode 1 default) | Skip Python pre-flight & post-flight scripts (Mode 2 text-only); labels `C7` as `[ESTIMATED — verify via wc -w]` |
| `fresh` / `for <slug>` | Ask 1-line gate only in profile-enabled workspaces | Explicitly choose no-profile (`fresh`) or mount an entity profile read-only (`for <slug>`) |

---

## Model-Tier Guidance (Empirical)

- **Frontier reasoning models:** `98.9%+` needle recall, `100%` exact-line verbatim quote grounding, `0%` noise leakage, `PASS` `<90s` human scan, and `≤25.0%` raw `wc -w` via Mode 1 verification.
- **Small / fast non-thinking models:** Always keep Mode 1 verification enabled (do not pass `--no-scripts`) to catch verbosity (`43%–59%`), quote drift, and role/owner fabrication.
