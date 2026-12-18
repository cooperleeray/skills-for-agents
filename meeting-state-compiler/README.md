[← Back to skills-for-agents](../README.md)

# meeting-state-compiler

![Version](https://img.shields.io/badge/version-v2.0.0-1F2937?style=flat-square)
[![Claude Code](https://img.shields.io/badge/Claude_Code-CLI_%26_Desktop-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-CLI_%26_Desktop-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-CLI_%26_IDE-4285F4?style=flat-square)](https://antigravity.google)
[![T3 Code](https://img.shields.io/badge/T3_Code-CLI_%26_Desktop-EC4899?style=flat-square)](https://t3.codes)

Turn any messy meeting transcript into a **verified 3-file Meeting Intelligence Suite** in one command — engineered for busy executives (`<60s`), deep human readers, and downstream AI agents with **zero drift across files**.

---

## What You Get on Every Default Run (3 Coordinated Markdown Files)

Running `/meeting-state-compiler` (or `$meeting-state-compiler`) **automatically generates all 3 outputs together** from a single verified backbone:

| Output File | Primary Reader | Purpose & What's Inside |
|---|---|---|
| **1. `<name>.summary.md`**<br>*(High-Level Summary)* | **Busy Humans** (`45–60s` scan) | Heavily compressed, ultra-skimmable brief covering the **exact same thru-line, major topics (`T1..Tn`), and IDs** as the Master doc — bottom line, key takeaways, finalized/reversed decisions, action owners (`[UNSPECIFIED]` highlighted), top risks & `"DO NOT"` guardrails. |
| **2. `<name>.master.md`**<br>*(Master Meeting Document)* | **Humans** (standalone record) + **Agents** (paired with `.state.md`) | Expanded, cohesive human document organized by **goals, thru-lines, and importance** (never chronology). Covers all 13 categories in full plain-English depth, including **5–12 curated high-value verbatim blockquotes** copied character-for-character from the transcript. |
| **3. `<name>.state.md`**<br>*(Compiled State Record)* | **Downstream Agents** & **Auditors** | Machine-exact backbone (`≤25%` length, `100%` exact-line 3–6w quotes on every item): Phase 0 Done-Contract, DRY 13-category registry, full 7-block Agent Handoff (dependency graph, clarification queue, authority map, guardrails, next-step triggers, audio audit), and Final `C1`–`C8` verification receipt. |

### Why 3 Outputs Instead of 1?
- **No compromise between readability and precision:** `.state.md` stays ultra-tight (`≤25%`) and machine-parseable; `.master.md` reads like an executive-grade standalone document; `.summary.md` gives you the entire call in under 60 seconds.
- **Zero drift by construction (Compile-First Pipeline):** The skill compiles and verifies **`.state.md` first**, then synthesizes **`.master.md`** and **`.summary.md`** strictly downstream using the **exact same canonical IDs** (`G#`, `T#`, `D#`, `X#`, `A#`, `IC#`, `R#`, `U#`, `Q#`, `F#`, `GR#`, `NL#`).
- **Complete Agent Intake:** Downstream agents drafting PRDs, Asana/Linear/Plane tickets, or next-call agendas ingest **`.master.md` + `.state.md`** together for both rich human nuance and deterministic machine graphs.

---

## Plain-English Overview: Why "Compile" Instead of "Summarize"?

A normal AI **summary** retells a meeting in chronological paragraphs (*"First the team discussed pricing, then legal raised a concern..."*). You still lose buried blockers, mid-call reversals, soft promises, and who actually owns what.

| Normal AI Summary | `meeting-state-compiler` (`v2.0.0`) |
|---|---|
| Retells the meeting in time order | Groups by **goal, thru-line, true stakes, and state changes** |
| Weights topics by airtime | Ranks by **real importance** (a 3-line outage cliff beats a 20-minute logo-color tangent) |
| Blends early ideas with final stances | Explicitly separates **Finalized**, **Tentative**, **Reversed Mid-Call**, and **Rejected** |
| Silently drops unowned tasks & soft promises | Surfaces `"someone should..."` (`Owner: [UNSPECIFIED]`), soft promises (`IC#`), quiet dissent (`U#`), and `"DO NOT"` guardrails (`GR#`) |
| Paraphrases quotes or invents owners/dates | **`100%` exact verbatim quotes** anchored to speaker + line number; never fabricates missing fields |
| One blob of text for every audience | **3 synchronized markdown files** (`.summary.md`, `.master.md`, `.state.md`) verified together |

---

## Does Running `/meeting-state-compiler` Run the Entire Suite?

**Yes — automatically, in one command.**

You never need to invoke separate prep, compile, summarize, or verify steps. One command runs the complete **5-step suite** end to end:

1. **Prep** — Counts exact transcript words, normalizes `.vtt`/`.srt`/pasted text into `L001` line numbers, and scans for `[inaudible]` / `[crosstalk]` gaps.
2. **Compile `.state.md` + Core Gate** — Produces the `≤25%` canonical state record and verifies it first so the factual foundation is rock-solid.
3. **Synthesize `.master.md`** — Builds the standalone Master Meeting Document from `.state.md` + curated exact verbatim blockquotes.
4. **Distill `.summary.md`** — Compresses `.master.md` + `.state.md` into a 45–60s executive digest with exact `T1..Tn` topic parity.
5. **Cross-Artifact Verify & Auto-Repair** — Runs `verify_compilation.py --master --summary` across all 3 files (checking `≤25%` on `.state.md`, `100%` verbatim quotes on `.state.md` and `.master.md`, canonical ID parity, topic & guardrail parity, `[UNSPECIFIED]` preservation, and summary skimmability), auto-repairing once if needed before delivering your final package.

---

## Quick Start (3 Ways to Run It)

Use `/meeting-state-compiler` in **Claude Code**, **Antigravity**, and **T3 Code** (Claude backend).  
Use `$meeting-state-compiler` in **Codex** and **T3 Code** (Codex backend / `$` composer).  
*(Works identically in both Desktop/IDE and CLI.)*

### 1. Run on a transcript file (`.txt`, `.md`, `.vtt`, `.srt`)
```text
/meeting-state-compiler ./meetings/q3_billing_sync.vtt
```
**What happens:** Runs the full 5-step suite, saves **`q3_billing_sync.state.md`**, **`q3_billing_sync.master.md`**, and **`q3_billing_sync.summary.md`** right next to your transcript, and displays the 45-second summary + file links in chat.

### 2. Paste a transcript right in chat
```text
/meeting-state-compiler
[00:00] Sarah: Let's lock the Q3 billing launch date today...
[00:24] Leo: Hold on — our payment gateway hits rate limits at 2x traffic...
```
**What happens:** Runs the full 5-step suite, saves all 3 files into `./meeting-outputs/<YYYY-MM-DD>-<meeting-slug>/{state.md,master.md,summary.md}` inside your workspace, and displays `summary.md` + file links in chat *(or prints all 3 delimited sections in chat if no workspace is open)*.

### 3. Run bare (on a transcript already in your conversation)
```text
/meeting-state-compiler
```
**What happens:** Automatically compiles the transcript already in your current chat into the full 3-file suite — or asks you for a paste / file path if none is in context yet.

---

## Where Your 3 Output Files Go

| How you run it | Where the files land |
|---|---|
| **Transcript file path** (`./calls/sync.vtt`) | `./calls/sync.state.md`, `./calls/sync.master.md`, `./calls/sync.summary.md` + summary preview in chat |
| **Pasted text in chat** (inside a workspace) | `./meeting-outputs/<YYYY-MM-DD>-<slug>/{state.md,master.md,summary.md}` + summary preview in chat |
| **Custom folder** (`--out-dir ./notes/q3`) | `./notes/q3/<stem>.state.md`, `<stem>.master.md`, `<stem>.summary.md` |
| **Custom base path** (`--out ./notes/q3.md`) | `./notes/q3.state.md`, `./notes/q3.master.md`, `./notes/q3.summary.md` |
| **Chat only** (`--chat-only`) | Prints directly in chat without writing any files |
| **Workspace with profiles** (`for <profile-slug>`) | `<active-workspace>/profiles/<slug>/runs/<run-id>/` |

> [!NOTE]
> Your original transcript is **never modified**, and nothing is **ever written inside the skill folder**.

---

## Options & Flags

All options are **optional** — omit them all for the default verified 3-file suite. Write them as flags or plain English:

| Flag (or Plain English) | Default | When to use it |
|---|---|---|
| `--out-dir <dir>` *(or "save to `<dir>`")* | Source folder (file) or `./meeting-outputs/<date>-<slug>/` (pasted) | Save all 3 markdown files into a specific directory |
| `--out <path>` | Derived from input | Set explicit base filename (`<stem>.state.md`, `<stem>.master.md`, `<stem>.summary.md`) |
| `--only <state\|master\|summary>` | `all` (generates all 3) | Emit only one artifact when you don't need the full package |
| `--chat-only` *(or "print in chat")* | Off | Print output directly in chat without saving files |
| `--max-ratio <N>` *(e.g., `--max-ratio 35`)* | `25` (`≤25%` raw `wc -w` on `.state.md`) | Raise the `.state.md` length ceiling on very short, dense calls (<1,500 words) |
| `--summary-max-words <N>` | `650` | Adjust the `.summary.md` word ceiling |
| `--no-scripts` *(or "text-only mode")* | Off (Python scripts run automatically) | Pure text-only Mode 2 without shell/Python scripts (`C7` labeled `[ESTIMATED]`) |
| `fresh` or `for <profile-slug>` | Only asked in profile-enabled workspaces | Run cleanly with no profile (`fresh`) or mount an entity profile read-only (`for acme`) |

### Examples with Options

```text
# Default full 3-file suite into a custom folder
/meeting-state-compiler ./recordings/launch_sync.vtt --out-dir ./docs/launch-meeting

# Short 8-minute call where 25% on .state.md is too tight
/meeting-state-compiler ./recordings/quick_standup.txt --max-ratio 35

# Only generate the High-Level Executive Summary (still grounded via internal state compile)
/meeting-state-compiler ./recordings/partner_call.srt --only summary --chat-only

# Codex / T3 Code Codex composer
$meeting-state-compiler ./recordings/partner_call.vtt --out-dir ./notes/partner-call
```

---

## What Each Artifact Includes vs. Excludes

| Section / Element | `.state.md` *(Machine Backbone)* | `.master.md` *(Standalone Human + Agent Co-Intake)* | `.summary.md` *(45–60s Digest)* |
|---|---|---|---|
| **All 13 Categories** (Identity, Goals, Topics, Takeaways, Decisions/Reversals, Rejected, Actions, Soft Promises, Risks, Tensions, Open Questions, Hard Data, Noise Log) | **Yes** — DRY single-line IDs (`≤25%` cap) | **Yes** — Full plain-English synthesis & readable tables | **Core highlights** — Same `T1..Tn` topics, key shifts, actions & top blockers (`≤650w`) |
| **Canonical IDs (`G#`, `T#`, `D#`, `A#`, `R#`, `GR#`...)** | **Yes** (Master definition) | **Yes** (100% ID parity) | **Yes** (`100%` Topic `T#` & Guardrail `GR#` parity) |
| **Verbatim Quotes (`100%` exact substring)** | Every item (3–6w surgical anchor) | **5–12 curated high-value blockquotes** | Omitted for skimmability (linked to Master/State) |
| **`[UNSPECIFIED]` & `[INFERRED FROM]` Gap Tags** | **Yes** (Strict) | **Yes** (100% preserved) | **Yes** (100% preserved on key owners/gaps) |
| **Sub-Topic Deep Dives (`T#.#`) & Full Hard-Data Catalog** | **Yes** (Compact) | **Yes** (Expanded & grouped) | Omitted (see Master) |
| **Phase 0 Contract, `14.2` Graph Syntax, `14.3` Queue, `14.6` Triggers, `C1`–`C8` Audit** | **Yes** (Full Section 3B Handoff) | Referenced via companion link (clean human reading) | Omitted (linked to State) |
| **Discarded Noise Log (`NL#`)** | Full 1-line log (Sec 13) | Full 1-line log (Appendix Sec 9) | 1-line count + audio defect flag |

---

## Miniature Before -> After Example

**Raw messy transcript snippet:**
> `L020` Sarah: Tentative plan is launching the new billing portal to all 500K users next Tuesday, Oct 8.  
> `L045–L066` *(20 turns debating dark navy vs. forest green email header colors)*  
> `L068` Leo: Quick warning — our `invoice-sync` worker hits 92% memory under 2x traffic and will crash checkout if all 500K users get emailed at once.  
> `L075` Sarah: Reversing the 100% Tuesday blast — 10% canary Oct 8, 100% Oct 11 gated on `<150ms` latency and `<60%` worker memory.  
> `L084` Sarah: Somebody needs to update the support help-center FAQ (`ERR_CARD_901`) before Tuesday.  
> `L088` Leo: NEVER run `migrate_ledgers.py` during business hours — it locks the billing table.

**What the 3 synchronized files produce:**
- **`.state.md`**: Ranks `T1` (`invoice-sync` OOM, `S=24`) #1, cuts the 20-turn color tangent to `NL3`, logs `D1 (Reversed)` -> `D2 (Finalized)`, flags `A3 Owner: [UNSPECIFIED]` in `14.3`, captures `GR1` in `14.5`, and passes `verify_compilation.py` (`≤25%`, `100%` exact quotes).
- **`.master.md`**: Opens with the meeting thru-line (*how a 2-line infrastructure warning pivoted an Oct 8 big-bang rollout into a gated canary*), synthesizes `T1` with Leo's exact blockquote (`> "hits 92% memory under 2x traffic and will crash checkout" — Leo (L068)`), renders a clean Action Plan table highlighting **`[UNSPECIFIED]`** on `A3`, highlights `GR1` in a Guardrails box, and links `./<name>.state.md` for downstream agents.
- **`.summary.md`**: Fits on one screen (`~380` words) with the exact same `T1` heading, `D1 -> D2` reversal callout, 4-column Action table (`A3` Owner: **`[UNSPECIFIED]`**), `GR1` guardrail, and links to both `.master.md` and `.state.md`.

---

## Install

### Quick install (one line per tool)
Copies `meeting-state-compiler` from GitHub into one tool. Rerun to update.

**Claude Code** *(CLI & Desktop — also discovered by T3 Code on Claude backend)*
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/meeting-state-compiler && cp -R "$t/meeting-state-compiler" ~/.claude/skills/ && rm -rf "$t"
```

**Codex** *(CLI & Desktop — also discovered by T3 Code on Codex backend)*
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && rm -rf ~/.agents/skills/meeting-state-compiler && cp -R "$t/meeting-state-compiler" ~/.agents/skills/ && rm -rf "$t"
```

**Antigravity** *(CLI & IDE)*
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && rm -rf ~/.gemini/config/skills/meeting-state-compiler && cp -R "$t/meeting-state-compiler" ~/.gemini/config/skills/ && rm -rf "$t"
```

Start a new agent session afterwards.

### Pinned install (`v2.0.0` symlinked across all surfaces)
```sh
V=meeting-state-compiler-v2.0.0
B=~/.local/share/agent-skills/skills-for-agents
git clone --branch "$V" --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$B/$V"
ln -sfn "$V" "$B/current"
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && ln -sfn "$B/current/meeting-state-compiler" "$d/meeting-state-compiler"
done
```

### Check the install
```sh
R=~/.local/share/agent-skills/skills-for-agents/current
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  [ "$(readlink -f "$d/meeting-state-compiler")" = "$(readlink -f "$R/meeting-state-compiler")" ] && echo "PASS $d/meeting-state-compiler" || echo "FAIL $d/meeting-state-compiler"
done
[ -f "$R/meeting-state-compiler/SKILL.md" ] && echo "PASS SKILL.md present" || echo "FAIL SKILL.md missing"
[ -f "$R/meeting-state-compiler/references/compiler-spec.md" ] && echo "PASS compiler-spec.md present" || echo "FAIL compiler-spec.md missing"
[ -f "$R/meeting-state-compiler/references/human-docs-spec.md" ] && echo "PASS human-docs-spec.md present" || echo "FAIL human-docs-spec.md missing"
python3 -B -c "import ast, sys; [ast.parse(open(p, encoding='utf-8').read(), filename=p) for p in sys.argv[1:]]" \
  "$R/meeting-state-compiler/scripts/prep_transcript.py" \
  "$R/meeting-state-compiler/scripts/verify_compilation.py" \
  && echo "PASS scripts syntax valid (zero-write AST check)" || echo "FAIL scripts syntax"
```

---

## Technical Reference & Direct CLI Usage

<details>
<summary>Direct CLI Helper Flags (for scripts, CI, or manual verification)</summary>

Both helpers require only **Python 3.9+ standard library** (zero `pip` dependencies). Always pass `-B` to avoid creating `__pycache__` files inside the read-only skill directory.

```sh
SKILL_DIR=~/.local/share/agent-skills/skills-for-agents/current/meeting-state-compiler
```

#### 1. `scripts/prep_transcript.py`
Pre-flight word-budget calculator, defect scanner, and `.vtt`/`.srt`/UTF-8 BOM -> `L###` normalizer.

| Argument / Flag | Required | Description |
|---|---|---|
| `<input>` | Yes | Path to `.txt`, `.md`, `.vtt`, or `.srt` transcript, or `-` to read from stdin |
| `--out-normalized <path>` | No | Write an `L001 [MM:SS] ...` normalized copy here if input lacks `L###` prefixes (or when reading stdin) |

**Outputs:** JSON to stdout (`format_detected`, `turn_count`, `source_words`, `target_cap_21pct`, `hard_cap_25pct`, `defect_marker_lines`, `compile_target_path`). Exit `0` on success, `2` on missing/empty input.

#### 2. `scripts/verify_compilation.py`
Deterministic post-flight verifier supporting single-file (`.state.md`) or full 3-artifact suite verification.

| Argument / Flag | Required | Description |
|---|---|---|
| `<transcript>` | Yes | Path to the `L###`-lined transcript file |
| `<output>` | Yes | Path to Artifact 1 (`.state.md`) |
| `--master <path>` | No | Path to Artifact 2 (`.master.md`) — enables 8 cross-artifact Master checks (9 headings, `.state.md` link, `100%` exact blockquote/quote verification, canonical ID parity `T#/D#/A#/R#/U#/Q#/GR#`, `[UNSPECIFIED]` preservation, defect coverage, zero exemplar bleed) |
| `--summary <path>` | No | Path to Artifact 3 (`.summary.md`) — enables 7 Summary checks (6 headings, companion links, `100%` Topic `T#` & Guardrail `GR#` parity, compression ceiling `≤55%` of Master & `≤summary-max-words`, `[UNSPECIFIED]` preservation, zero exemplar bleed) |
| `--max-ratio <float>` | No | Raw `wc -w` compression ceiling percentage for `.state.md` (default: `25.0`) |
| `--summary-max-words <int>` | No | Word-count ceiling for `.summary.md` (default: `650`) |

**Exit codes:** `0` = all checks PASS across all provided artifacts; `1` = one or more checks FAIL (prints exact failure JSON for targeted repair); `2` = missing input file.

```sh
# Verify all 3 outputs together
python3 -B "$SKILL_DIR/scripts/verify_compilation.py" \
  /tmp/call_lined.txt ./calls/sync.state.md \
  --master ./calls/sync.master.md \
  --summary ./calls/sync.summary.md \
  --max-ratio 25.0 --summary-max-words 650
```

</details>

<details>
<summary>Scoring Rubric, 5-Signal Sweep & Empirical Benchmark Scorecard</summary>

- **Quantitative Signal-Ranking Rubric (`S = GL + SC + BR + BP + UR`, max `25`):** Scores every Topic/Sub-Topic `0–5` on Goal Leverage (`GL`), State-Change Magnitude (`SC`), Blast Radius (`BR`), Blocking Power (`BP`), and Unresolved Risk (`UR`). Tiers: `Tier 1 Critical (18–25)`, `Tier 2 High (12–17)`, `Tier 3 Supporting (6–11)`, `EXCLUDE (0–5 -> Discarded Noise Log)`. Airtime is never a scoring input.
- **5-Signal Sweep:** (A) Mid-call reversals & goal pivots, (B) Unowned tasks (`Owner: [UNSPECIFIED]`), soft promises (`IC#`), & quiet dissent (`U#`), (C) Passing `"DO NOT / NEVER"` guardrails (`GR#`), (D) Decision-relevant hard metrics & artifacts (`F#`), (E) Literal `[inaudible]`/`[crosstalk]`/`[muffled]`/`[unclear]` defect audit (`14.7`).
- **Benchmark Validation (24 blind runs across 3 adversarial transcripts, `11,752` words, `90` planted needles, `36%–54%` filler + live Mode 1 3-artifact E2E verification):**
  - **Frontier reasoning tier:** `98.9%–100%` needle recall (`30/30` on Mode 1 E2E), `100.0%` exact-line & speaker verbatim quote grounding, `0.00%` noise leakage (`16/16` traps logged), `0` silent drops, `≤25.0%` raw `wc -w` on `.state.md` via Mode 1 verification, `100%` cross-artifact ID & topic parity across `.master.md` and `.summary.md`.
  - **Small / fast non-thinking tier (`flash_lite`):** `83.3%` needle recall, `0.00%` noise leakage, `0` quoteless citations — always keep Mode 1 verification enabled (do not pass `--no-scripts`).

</details>

<details>
<summary>Surface Compatibility Matrix (Desktop/IDE & CLI)</summary>

| Surface | Skills Directory | Explicit Invocation | Auto-Activation |
|---|---|---|---|
| **Claude Code** (`claude` CLI & Desktop) | `~/.claude/skills/meeting-state-compiler` | `/meeting-state-compiler` | Yes |
| **Antigravity** (`agy` CLI & IDE) | `~/.gemini/config/skills/meeting-state-compiler` | `/meeting-state-compiler` | Yes |
| **Codex** (`codex` CLI & Desktop) | `~/.agents/skills/meeting-state-compiler` | `$meeting-state-compiler` | Yes (`agents/openai.yaml`) |
| **T3 Code** (`t3code` CLI & Desktop/Web) | Active backend (`~/.claude/skills` or `~/.agents/skills`) | `/meeting-state-compiler` or `$meeting-state-compiler` | Inherits active backend |

</details>

## Files

- [`SKILL.md`](SKILL.md) — Skill definition (`v2.0.0`), 5-step compile-first pipeline, 3-file output routing & flags
- [`references/compiler-spec.md`](references/compiler-spec.md) — Artifact 1 (`.state.md`) canonical specification, rubric & budgets
- [`references/human-docs-spec.md`](references/human-docs-spec.md) — Artifacts 2 & 3 (`.master.md` & `.summary.md`) formatting standard, quote curation & cross-artifact parity rules
- [`scripts/prep_transcript.py`](scripts/prep_transcript.py) — Pre-flight word-budget calculator, defect scanner & `.vtt`/`.srt`/BOM -> `L###` normalizer
- [`scripts/verify_compilation.py`](scripts/verify_compilation.py) — Deterministic post-flight verifier for `.state.md` and full 3-artifact suite (`--master`, `--summary`)
- [`agents/openai.yaml`](agents/openai.yaml) — Codex invocation policy (`allow_implicit_invocation: true`)
