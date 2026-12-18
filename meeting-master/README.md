[← Back to skills-for-agents](../README.md)

# meeting-master

![Version](https://img.shields.io/badge/version-v1.0.1-1F2937?style=flat-square)
[![Claude Code](https://img.shields.io/badge/Claude_Code-CLI_%26_Desktop-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-CLI_%26_Desktop-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-CLI_%26_IDE-4285F4?style=flat-square)](https://antigravity.google)
[![T3 Code](https://img.shields.io/badge/T3_Code-CLI_%26_Desktop-EC4899?style=flat-square)](https://t3.codes)

Turn any messy meeting transcript into a **verified 3-file Meeting Intelligence Suite** in one command — built with a **Narrative-First, Cognitive-Freedom** two-engine architecture so human documents read like an engaging, deeply reasoned Chief-of-Staff briefing while machine state stays compact and deterministic.

*(Supersedes `meeting-state-compiler` `v1.x–v2.x` by decoupling human narrative synthesis from machine state compilation so human documents are never dehydrated by `≤25%` compression limits.)*

---

## What You Get on Every Default Run (3 Coordinated Markdown Files)

Running `/meeting-master` (or `$meeting-master`) **automatically generates all 3 outputs together** with zero drift across files:

| Output File | Primary Reader | Length Policy | Purpose & What's Inside |
|---|---|---|---|
| **1. `<name>.master.md`**<br>*(Master Meeting Record)* | **Humans** (deep read & durable institutional memory) + **Agents** (paired with `.state.md`) | **Uncompressed** *(write everything important in full)* | Authored **first**, straight from the raw transcript with zero compression anxiety. Opens with **The Story of the Meeting**, gives pivotal topics dedicated multi-paragraph chapters explaining *why each matters* and *how it connects to goals*, weaves vivid full-thought verbatim quotes (`100%` exact substrings), and preserves every decision, mid-call reversal, rejected option, unowned `[UNSPECIFIED]` action item, soft promise, `"DO NOT"` guardrail, tension, open question, hard metric, and filtered noise log. |
| **2. `<name>.summary.md`**<br>*(Executive Meeting Brief)* | **Busy Humans** (`2–5 min` enjoyable read) | **Scaled to meeting size** *(`~450–850w` short calls · `~900–1,400w` medium/long · `~1,300–2,000w` marathon 25k+ word summits)* | Distilled from `.master.md` for effortless executive scanning without cramped telegraphic shorthand. Mirrors the **exact same thru-line and `T1..Tn` topics**, includes **2–5 signature verbatim quotes**, uses clean 1-row-per-task action tables (never slash-crammed cells), and preserves every mid-call reversal, `"DO NOT"` guardrail, and `[UNSPECIFIED]` gap. |
| **3. `<name>.state.md`**<br>*(Compiled State Record)* | **Downstream Agents** & **Auditors** | **`≤25%` raw `wc -w`** *(proportional sub-budgets)* | Compiled **second** in a cleanly decoupled pass. Ultra-compact machine backbone with quantitative `S`-scoring, all 13 categories, `100%` exact-line 3–6w quotes, complete 7-block Agent Handoff (dependency graph, clarification queue, authority map, guardrails, next-step triggers, audio audit), and 5-Signal Catch-and-Backfill recall verification. |

---

## Why Two Separated Engines (Narrative-First + Decoupled State Compiler)?

When a single pass tries to compress a 3-hour meeting to `≤25%` *first* and then "expand" those stubs back into a human summary, the human output loses narrative flow, nuance, and voice. `meeting-master` separates the two cognitive jobs cleanly using **Progressive Spec Loading**:

1. **Prep (`scripts/prep_transcript.py`)** — Normalizes `.vtt`/`.srt`/pasted transcripts into `L001` lines, computes scaled `.summary.md` & `.state.md` budgets, and scans for `[inaudible]` / `[crosstalk]` markers.
2. **Engine 1 — Narrative Master & Executive Brief (Pass 1)** — Loads **only** `references/narrative-master-spec.md` and the raw lined transcript (compiler compression rules are not even in context). Reasons deeply about the meeting's story, stakes, and natural chapter depth, writes the uncompressed **`<name>.master.md`**, and distills the scaled, quote-enriched **`<name>.summary.md`**.
3. **Engine 2 — Decoupled State Compiler & Backfill (Pass 2)** — Loads `references/state-compiler-spec.md` *after* Pass 1, aligns to `.master.md`'s exact canonical IDs (`G#`, `T#`, `D#`, `A#`, `GR#`...), compiles **`<name>.state.md`** (`≤25%`), and runs the **5-Signal Sweep** directly against the transcript — automatically backfilling any newly caught buried needle into `.master.md` (and `.summary.md` if major).
4. **Boundary-Only Verification (`scripts/verify_suite.py`)** — Verifies real hard boundaries across all generated files (`100%` character-exact verbatim quotes including full blockquotes, canonical ID & topic/guardrail parity, `[UNSPECIFIED]` & audio-defect honesty, zero slash-crammed action tables, dynamic summary ceiling, `.state.md` `≤25%` & handoff consistency, zero exemplar bleed) without policing human prose headings or style.

---

## Quick Start (3 Ways to Run It)

Use `/meeting-master` in **Claude Code**, **Antigravity**, and **T3 Code** (Claude backend).  
Use `$meeting-master` in **Codex** and **T3 Code** (Codex backend / `$` composer).  
*(Works identically in Desktop/IDE and CLI.)*

### 1. Run on a transcript file (`.txt`, `.md`, `.vtt`, `.srt`)
```text
/meeting-master ./meetings/q3_strategy_sync.vtt
```
**What happens:** Runs all 4 stages end to end, writes **`q3_strategy_sync.master.md`**, **`q3_strategy_sync.summary.md`**, and **`q3_strategy_sync.state.md`** right next to your transcript, and displays the executive brief + file links in chat.

### 2. Paste a transcript right in chat
```text
/meeting-master
[00:00] Sarah: Let's lock the Q3 billing launch date today...
[00:24] Leo: Hold on — our payment gateway hits rate limits at 2x traffic...
```
**What happens:** Saves all 3 files into `./meeting-outputs/<YYYY-MM-DD>-<meeting-slug>/{master.md,summary.md,state.md}` inside your workspace and shows the executive brief + links in chat *(or prints clearly delimited sections in chat if no workspace is open)*.

### 3. Run bare (on a transcript already in your conversation)
```text
/meeting-master
```
**What happens:** Processes the transcript already in chat — or asks once for a paste or file path.

---

## Where Your Output Files Go

| How you run it | Where the files land |
|---|---|
| **Transcript file path** (`./calls/sync.vtt`) | `./calls/sync.master.md`, `./calls/sync.summary.md`, `./calls/sync.state.md` + brief preview in chat |
| **Pasted text in chat** (inside a workspace) | `./meeting-outputs/<YYYY-MM-DD>-<slug>/{master.md,summary.md,state.md}` + brief preview in chat |
| **Custom folder** (`--out-dir ./notes/q3`) | `./notes/q3/<stem>.master.md`, `<stem>.summary.md`, `<stem>.state.md` |
| **Custom base path** (`--out ./notes/q3.md`) | `./notes/q3.master.md`, `./notes/q3.summary.md`, `./notes/q3.state.md` |
| **Chat only** (`--chat-only`) | Prints directly in chat without writing files |
| **Workspace with profiles** (`for <profile-slug>`) | `<active-workspace>/profiles/<slug>/runs/<run-id>/` |

> [!NOTE]
> Your source transcript is **never modified**, and nothing is **ever written inside the skill folder**.

---

## Options & Flags

All options are **optional** — omit them all for the default verified 3-file suite. Write them as flags or plain English:

| Flag (or Plain English) | Default | When to use it |
|---|---|---|
| `--only <all\|human\|master\|summary\|state>` | `all` (all 3 files) | Emit only human docs (`human` = `.master.md` + `.summary.md`), only `.master.md`, only `.summary.md`, or only the machine `.state.md` |
| `--out-dir <dir>` *(or "save to `<dir>`")* | Source folder (file) or `./meeting-outputs/<date>-<slug>/` (pasted) | Save outputs into a specific directory |
| `--out <path>` | Derived from input | Set an explicit base filename stem |
| `--chat-only` *(or "print in chat")* | Off | Print directly in chat without saving files |
| `--summary-max-words <N>` | Auto-scaled lexical words (`min(2500, 35% of source, 750 + 0.07 × source)`) | Override the `.summary.md` lexical word-count ceiling |
| `--max-ratio <N>` *(e.g., `--max-ratio 35`)* | `25` (`≤25%` raw `wc -w` on `.state.md`) | Raise the `.state.md` length ceiling on very short, dense calls (<1,500 words) |
| `--no-scripts` *(or "text-only mode")* | Off (Python scripts run automatically) | Pure text-only Mode 2 without shell/Python scripts (`C7` marked `[ESTIMATED]`) |
| `fresh` or `for <profile-slug>` | Only asked in profile-enabled workspaces | Run cleanly with no profile (`fresh`) or mount an entity profile read-only (`for acme`) |

### Examples with Options
```text
# Default full 3-file suite into a custom folder
/meeting-master ./recordings/core_team_sync.md --out-dir ./docs/core-sync

# Human-first narrative suite only (.master.md + .summary.md, skip .state.md)
/meeting-master ./recordings/board_review.vtt --only human

# Machine state compiler only (.state.md) with relaxed ratio for a 10-min standup
/meeting-master ./recordings/quick_standup.txt --only state --max-ratio 35

# Codex / T3 Code Codex composer
$meeting-master ./recordings/partner_call.vtt --out-dir ./notes/partner-call
```

---

## What Each Artifact Includes vs. Excludes

| Element | `.master.md` *(Uncompressed Narrative Record)* | `.summary.md` *(Scaled Executive Brief)* | `.state.md` *(Machine Backbone)* |
|---|---|---|---|
| **Narrative Story & Human Voice** | **Full** — Story front door, adaptive multi-paragraph chapters, zero inline ID soup | **Concise** — 1–2 paragraph story + clean prose topic digests (`~2–5 min` read) | Terse plain-English DRY bullets (`≤25%` cap) |
| **Verbatim Quotes (`100%` exact substring)** | **Rich full-thought blockquotes** (2–4 per major chapter + every soft promise) | **2–5 signature verbatim blockquotes** capturing the room's voice | Every entity (3–6w surgical exact-line anchor) |
| **All Core Categories** (Goals/Shifts, Ranked Topics + Why + Goal Links, Takeaways, Decisions/Reversals, Rejected, Actions, Soft Promises, Guardrails, Risks, Tensions, Open Questions, Hard Data, Noise Log) | **Yes — written in full** (zero `"etc."`, 1-row-per-task tables) | **Yes — distilled** (exact `T1..Tn` parity, all `GR#` guardrails, clean 1-row-per-task table) | **Yes — all 13 categories** + `S`-scores |
| **`[UNSPECIFIED]` Honesty & Canonical IDs** | **Yes** (clean non-intrusive anchors) | **Yes** (Topic `T#`, Action `A#`, Guardrail `GR#` parity) | **Yes** (Master machine registry) |
| **7-Block Agent Handoff (`14.1`–`14.7`), Phase 0 & `C1`–`C8` Audit** | Linked via companion `.state.md` (clean human reading) | Linked via companion `.state.md` | **Yes** (Dependency graph, clarification queue, authority map, triggers, audio audit) |

---

## Install

### Quick install (one line per tool)
Copies `meeting-master` from GitHub into one tool. Rerun to update.

**Claude Code** *(CLI & Desktop — also discovered by T3 Code on Claude backend)*
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/meeting-master && cp -R "$t/meeting-master" ~/.claude/skills/ && rm -rf "$t"
```

**Codex** *(CLI & Desktop — also discovered by T3 Code on Codex backend)*
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && rm -rf ~/.agents/skills/meeting-master && cp -R "$t/meeting-master" ~/.agents/skills/ && rm -rf "$t"
```

**Antigravity** *(CLI & IDE)*
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && rm -rf ~/.gemini/config/skills/meeting-master && cp -R "$t/meeting-master" ~/.gemini/config/skills/ && rm -rf "$t"
```

Start a new agent session afterwards.

### Pinned install (immutable GitHub release across all surfaces — Recommended)
Clones directly from the immutable GitHub release tag (`v2.0.1` or `meeting-master-v1.0.1`) and installs real directories inside each surface's native skills root (zero `~/.local/share/` symlinks, which Antigravity blocks in workspace sessions):

```sh
V=v2.0.1
t=$(mktemp -d) && git clone -q --branch "$V" --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t"
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && rm -rf "$d/meeting-master" && cp -R "$t/meeting-master" "$d/meeting-master"
done
rm -rf "$t"
```

*(Upgrading from `meeting-state-compiler`? Remove the old skill folder with `rm -rf ~/.claude/skills/meeting-state-compiler ~/.agents/skills/meeting-state-compiler ~/.gemini/config/skills/meeting-state-compiler` so slash-command autocomplete stays clean.)*

### Check the install
```sh
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  P="$d/meeting-master"
  [ -d "$P" ] && [ ! -L "$P" ] && echo "PASS $P (real directory)" || echo "FAIL $P (missing or symlink)"
  [ -f "$P/SKILL.md" ] && [ -f "$P/references/narrative-master-spec.md" ] && [ -f "$P/references/state-compiler-spec.md" ] && echo "PASS $P specs present" || echo "FAIL $P specs missing"
  python3 -B -c "import ast, sys; [ast.parse(open(p, encoding='utf-8').read(), filename=p) for p in sys.argv[1:]]" \
    "$P/scripts/prep_transcript.py" "$P/scripts/verify_suite.py" \
    && echo "PASS $P scripts valid (zero-write AST)" || echo "FAIL $P scripts"
done
```

---

## Technical Reference & Direct CLI Usage

<details>
<summary>Direct CLI Helper Flags (Python 3.9+ stdlib only)</summary>

Both scripts require zero `pip` dependencies. Always pass `-B` to avoid creating `__pycache__` files inside the read-only skill directory.

```sh
SKILL_DIR=~/.gemini/config/skills/meeting-master
```

#### 1. `scripts/prep_transcript.py`
Pre-flight `.md` (preserves `#` headings verbatim, strips leading YAML frontmatter), `.vtt`, `.srt`, and UTF-8 BOM -> `L###` normalizer, dynamic budget calculator, and audio-defect scanner.

| Argument / Flag | Required | Description |
|---|---|---|
| `<input>` | Yes | Path to `.txt`, `.md`, `.vtt`, or `.srt` transcript, or `-` for stdin |
| `--out-normalized <path>` | No | Write an `L001 ...` normalized copy here if input lacks `L###` prefixes (or has stripped YAML frontmatter) |

**Outputs:** JSON with `format_detected`, `frontmatter_detected`, `frontmatter_lines`, `turn_count`, `source_words`, `master_policy` (`"uncompressed"`), `summary_target_range`, `summary_max_words`, `state_target_cap_21pct`, `state_hard_cap_25pct`, `recommended_state_max_ratio`, `small_transcript_hint`, `defect_marker_lines`, and `compile_target_path`.

#### 2. `scripts/verify_suite.py`
Boundary-only deterministic post-flight verifier supporting any combination of `--master`, `--summary`, and `--state`.

| Argument / Flag | Required | Description |
|---|---|---|
| `<transcript>` | Yes | Path to the `L###`-lined transcript file |
| `--master <path>` | Optional* | Verify `.master.md` (`100%` exact full/inline quotes, zero slash-crammed rows, companion links, audio defect honesty, zero exemplar bleed, plus canonical ID & `[UNSPECIFIED]` parity when paired with `--state`) |
| `--summary <path>` | Optional* | Verify `.summary.md` (`100%` exact signature quotes, scaled ceiling, zero slash-crammed rows, Topic `T#` & Guardrail `GR#` parity, `[UNSPECIFIED]` preservation, companion links) |
| `--state <path>` | Optional* | Verify `.state.md` (`≤25%` raw `wc -w`, `100%` exact-line 3–6w quotes, zero quoteless citations, all 13 categories + `14.1`–`14.7`, `14.3`/`14.6` consistency, anti-cramming, defect honesty) |
| `--max-ratio <float>` | No | Raw `wc -w` compression ceiling percentage for `.state.md` (default: `25.0`) |
| `--summary-max-words <int>` | No | Override dynamic scaled word ceiling for `.summary.md` |

*\*Provide at least one of `--master`, `--summary`, or `--state`. Exit codes: `0` = PASS, `1` = FAIL (exact failure JSON), `2` = input error.*

Verify full 3-artifact suite:

```sh
python3 -B "$SKILL_DIR/scripts/verify_suite.py" /tmp/call_lined.txt \
  --master ./calls/sync.master.md \
  --summary ./calls/sync.summary.md \
  --state ./calls/sync.state.md
```

Verify human-only run (`--only human`):

```sh
python3 -B "$SKILL_DIR/scripts/verify_suite.py" /tmp/call_lined.txt \
  --master ./calls/sync.master.md \
  --summary ./calls/sync.summary.md
```

</details>

<details>
<summary>Surface Compatibility Matrix (Desktop/IDE & CLI)</summary>

| Surface | Skills Directory | Explicit Invocation | Auto-Activation |
|---|---|---|---|
| **Claude Code** (`claude` CLI & Desktop) | `~/.claude/skills/meeting-master` | `/meeting-master` | Yes |
| **Antigravity** (`agy` CLI & IDE) | `~/.gemini/config/skills/meeting-master` | `/meeting-master` | Yes |
| **Codex** (`codex` CLI & Desktop) | `~/.agents/skills/meeting-master` | `$meeting-master` | Yes (`agents/openai.yaml`) |
| **T3 Code** (`t3code` CLI & Desktop/Web) | Active backend (`~/.claude/skills` or `~/.agents/skills`) | `/meeting-master` or `$meeting-master` | Inherits active backend |

</details>

## Files

- [`SKILL.md`](SKILL.md) — Skill definition (`v1.0.1`), progressive two-engine pipeline, routing & options
- [`CHANGELOG.md`](CHANGELOG.md) — Version history starting with the two-engine architecture & rename
- [`references/narrative-master-spec.md`](references/narrative-master-spec.md) — Engine 1 specification (`.master.md` & `.summary.md`)
- [`references/state-compiler-spec.md`](references/state-compiler-spec.md) — Engine 2 specification (`.state.md` machine compiler & 5-signal backfill)
- [`scripts/prep_transcript.py`](scripts/prep_transcript.py) — Pre-flight `.md`/`.vtt`/`.srt`/BOM normalizer (YAML frontmatter + heading-preserving), dynamic budget calculator & defect scanner
- [`scripts/verify_suite.py`](scripts/verify_suite.py) — Boundary-only deterministic post-flight verifier for 1 to 3 artifacts
- [`agents/openai.yaml`](agents/openai.yaml) — Codex invocation policy (`allow_implicit_invocation: true`)
