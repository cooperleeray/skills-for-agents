---
name: meeting-master
description: >-
  Turn any messy meeting transcript (.txt, .md, .vtt, .srt, or pasted notes) into a
  verified 3-artifact Meeting Intelligence Suite using a Narrative-First, Cognitive-Freedom
  architecture: (1) uncompressed, human-grade Master Meeting Record (.master.md) with vivid
  verbatim quotes, (2) scaled Executive Meeting Brief (.summary.md) with signature quotes,
  and (3) decoupled ≤25% Machine State Record (.state.md) with 13 categories + 7-block agent
  handoff and 5-signal catch-and-backfill. Running /meeting-master runs the full pipeline.
license: MIT
compatibility: claude, codex, antigravity, t3-code
metadata:
  version: "1.0.0"
---

# Meeting Master (`v1.0.0`)

Turns any raw meeting transcript into a **verified 3-file Meeting Intelligence Suite** — engineered under the **Agent Cognitive Freedom Standard** so human documents read like an insightful, enjoyable Chief-of-Staff briefing while machine state stays compact and deterministic:

1. **`<stem>.master.md` — Master Meeting Record:** Uncompressed, narrative-first institutional record authored directly from the raw transcript with adaptive deep-dive chapters, natural human voice, full-thought verbatim quotes, and zero `"etc."` truncation.
2. **`<stem>.summary.md` — Executive Meeting Brief:** Enjoyable, scaled-length executive brief (`~2–5 min` read, scaled to meeting size — never a `650w` straitjacket) mirroring `.master.md`'s exact thru-line and topic structure, enriched with 2–5 signature verbatim quotes.
3. **`<stem>.state.md` — Compiled State Record:** Decoupled machine-exact backbone (`≤25%` length, `100%` exact-line 3–6w quotes, all 13 categories + 7-block agent handoff) aligned to `.master.md`'s canonical IDs, doubling as a 5-Signal Catch-and-Backfill recall audit.

## Operator Intent & Done Criteria

Done means all generated artifacts:
- Are **100% grounded** in the transcript (`0` hallucinations, `100%` character-exact verbatim quotes with speaker + `L###`, explicit `[UNSPECIFIED]` on every unstated owner/deadline/authority/mitigation, honest audio-defect reporting).
- Keep **narrative prose free of machine-compression bleed** and inline ID clutter, while maintaining **exact canonical ID parity** (`G#`, `T#`, `D#`, `X#`, `A#`, `IC#`, `R#`, `U#`, `Q#`, `GR#`, `F#`, `NL#`) across all files.
- Pass `scripts/verify_suite.py` with exit `0` on real boundaries (or Mode 2 self-audit if `--no-scripts`).

---

## Default Pipeline (Progressive-Loaded Two-Engine Flow on Bare `/meeting-master`)

Invoking `/meeting-master` (Claude Code, Antigravity, T3 Code Claude backend) or `$meeting-master` (Codex, T3 Code Codex backend) **automatically runs all 4 stages end to end**:

### Stage 1: Locate Input & Pre-Flight Prep
- Use the provided file path (`.txt`, `.md`, `.vtt`, `.srt`) or pasted transcript. If invoked bare with no transcript attached, use the transcript already in chat; if none exists, ask once: *"Paste your transcript or provide its file path (`.txt`, `.md`, `.vtt`, `.srt`)."*
- *(Automatic when shell/Python is available; skipped with `--no-scripts`)* Run:
  ```text
  python3 -B scripts/prep_transcript.py <input> --out-normalized /tmp/mm_<slug>_lined.txt
  ```
  (Script path relative to this skill directory; never modify the source file or write inside the skill directory.) Captures exact `source_words`, scaled `summary_max_words`, `state_target_cap_21pct` / `state_hard_cap_25pct`, and literal `[inaudible]`/`[crosstalk]`/`[muffled]`/`[unclear]` lines.

### Stage 2 (Pass 1): Native Narrative Master & Executive Summary — Engine 1
- **Progressive Loading Rule (Hard Boundary):** Read **ONLY** [`references/narrative-master-spec.md`](references/narrative-master-spec.md) and the lined transcript during Pass 1. **Do NOT load `state-compiler-spec.md` yet** so compression micro-rules never bleed into human prose.
- Reason natively about the meeting's story, stakes, room dynamics, and natural chapter weights before writing.
- Write **`<stem>.master.md`** directly from the lined transcript (no compression cap; adaptive chapter depth; full-thought verbatim quotes; clean ID anchors).
- Distill **`<stem>.summary.md`** directly from `<stem>.master.md` + lined transcript (scaled length, narrative flow, 2–5 signature verbatim quotes, clean 1-row-per-action table, exact `T1..Tn` parity).
- *(If `--only human`, `--only master`, or `--only summary` is requested, skip Stage 3 and go directly to Stage 4.)*

### Stage 3 (Pass 2): Decoupled Machine State Compiler & Backfill — Engine 2
- *After* Pass 1 artifacts are written to disk, load [`references/state-compiler-spec.md`](references/state-compiler-spec.md). *(On surfaces supporting isolated subagents, you may optionally delegate Pass 2 to a clean subagent with the lined transcript and `<stem>.master.md`; otherwise run it directly here.)*
- Run the deterministic **5-Signal Sweep** against the lined transcript, align all canonical IDs (`G#`, `T#`, `D#`, `X#`, `A#`, `IC#`, `R#`, `U#`, `Q#`, `GR#`, `F#`, `NL#`) to `<stem>.master.md`, and compile **`<stem>.state.md`** (`≤25%` raw `wc -w`, `100%` 3–6w quotes, 13 categories + `14.1`–`14.7` agent handoff).
- **Catch-and-Backfill Hook:** If the 5-Signal Sweep uncovers any buried needle Pass 1 missed (e.g., an unowned task, soft promise, passing `"DO NOT"` guardrail, or audio defect), patch it cleanly into `<stem>.master.md` (and `<stem>.summary.md` if it is a Topic, Guardrail, Reversal, or Action Item) so all three artifacts stay 100% synchronized.
- *(If `--only state` is requested, skip Stage 2 and run Stage 3 directly against the lined transcript.)*

### Stage 4 (Pass 3): Boundary-Only Suite Verification & Delivery
- Run deterministic boundary verification (passing only the generated artifacts):
  ```text
  python3 -B scripts/verify_suite.py <lined_transcript> \
    --master <master_path> --summary <summary_path> --state <state_path>
  ```
  *(Pass `--max-ratio <N>` or `--summary-max-words <M>` if overridden.)*
- Checks earned hard boundaries only — `100%` verbatim quote accuracy across all files, canonical ID & topic/guardrail parity, `[UNSPECIFIED]` & audio-defect honesty, zero slash-crammed tables, dynamic summary scaling, `.state.md` `≤25%` & handoff consistency, and zero exemplar bleed — without policing human prose headings or style.
- If exit `1`, execute **at most 1 targeted repair pass** on the flagged failures and re-verify. Delete any `/tmp/mm_*_lined.txt` scratch file when finished.
- Deliver a crisp chat receipt with clickable file links, PASS/FAIL metrics, and an inline preview of `<stem>.summary.md`.

---

## Deterministic Output Routing

| How You Invoked It | Default Output Location |
|---|---|
| **Transcript file path** (e.g., `./calls/q3_sync.vtt`) | `./calls/q3_sync.master.md`, `./calls/q3_sync.summary.md`, `./calls/q3_sync.state.md` + summary preview & links in chat |
| **Pasted transcript in chat** (inside a workspace) | `./meeting-outputs/<YYYY-MM-DD>-<meeting-slug>/{master.md,summary.md,state.md}` + summary preview & links in chat *(if no active workspace exists, prints delimited sections in chat)* |
| **`--out-dir <dir>`** (or *"save to `<dir>`"*) | `<dir>/<stem>.master.md`, `<dir>/<stem>.summary.md`, `<dir>/<stem>.state.md` |
| **`--out <path/name.md>`** | Uses parent dir + stem to write `<stem>.master.md`, `<stem>.summary.md`, `<stem>.state.md` |
| **`--chat-only`** (or *"print in chat"*) | Prints output directly in chat without writing files |
| **Active profile lens** (`for <slug>` in a profile-enabled workspace) | `<active-workspace>/profiles/<slug>/runs/<run-id>/` |

- **Zero-Pollution Guarantee:** Never write temp files, `__pycache__`, or outputs inside `~/.claude/skills`, `~/.agents/skills`, or `~/.gemini/config/skills`.

---

## Supported Options & Flags

All options are optional — a bare `/meeting-master` runs the full 3-artifact suite with sensible defaults:

| Option | Default | Effect |
|---|---|---|
| `--only <all\|human\|master\|summary\|state>` | `all` | Choose full suite (`all`), narrative docs only (`human` = `.master.md` + `.summary.md`), or a single artifact |
| `--out-dir <dir>` | Source folder (file) or `./meeting-outputs/<date>-<slug>/` (pasted) | Directory where output files are written |
| `--out <path>` | Derived from input | Explicit base filename stem |
| `--chat-only` | Off | Print directly in chat; write no files |
| `--summary-max-words <N>` | Auto-scaled lexical words (`min(2500, 35% of source, 750 + 0.07×words)`) | Override `.summary.md` lexical word-count ceiling |
| `--max-ratio <N>` | `25` (`25%` raw `wc -w`) | Override `.state.md` compression ceiling (e.g., `--max-ratio 35` for very short dense calls) |
| `--no-scripts` | Off (Python verification default) | Pure text-only Mode 2 without shell/Python scripts (`C7` marked `[ESTIMATED]`) |
| `fresh` / `for <slug>` | Asked only in profile-enabled workspaces | Run cleanly (`fresh`) or mount an entity profile read-only (`for <slug>`) |
