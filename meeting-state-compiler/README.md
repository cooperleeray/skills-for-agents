[← Back to skills-for-agents](../README.md)

# meeting-state-compiler

![Version](https://img.shields.io/badge/version-v1.0.1-1F2937?style=flat-square)
[![Claude Code](https://img.shields.io/badge/Claude_Code-CLI_%26_Desktop-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-CLI_%26_Desktop-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-CLI_%26_IDE-4285F4?style=flat-square)](https://antigravity.google)
[![T3 Code](https://img.shields.io/badge/T3_Code-CLI_%26_Desktop-EC4899?style=flat-square)](https://t3.codes)

Turn any messy meeting transcript into a **verified, 1-page decision & execution brief** in one command.

---

## Plain-English Overview: Why "Compile" Instead of "Summarize"?

A normal AI **summary** retells a meeting in chronological paragraphs (*"First the team discussed pricing, then legal raised a concern, and someone agreed to follow up..."*). You still miss buried blockers, reversed decisions, soft promises, and who actually owns what.

**Compiling** treats a meeting like source code — stripping away small talk and circular chatter, and emitting a **structured state update** (`≤25%` of the transcript length) where every single fact is backed by an exact verbatim quote and line number:

| Normal AI Summary | `meeting-state-compiler` |
|---|---|
| Retells the meeting in time order | Groups by **goal, true importance, and what changed** |
| Gives the most space to whatever people talked about longest | Ranks topics by **real stakes** (a 3-line outage risk beats a 20-minute t-shirt debate) |
| Blends early ideas with final decisions | Explicitly separates **Finalized**, **Tentative**, **Reversed Mid-Call**, and **Rejected** |
| Silently drops unowned tasks & casual promises | Captures `"someone should..."` (`Owner: [UNSPECIFIED]`), soft promises, quiet pushback, and `"DO NOT"` rules |
| Invents fake precision or paraphrases quotes | **`100%` exact verbatim quotes** with speaker + line number; never guesses missing owners or dates |
| Requires reopening the transcript before acting | Includes an **Agent Handoff** block ready for follow-up PRD, Linear, Plane, or Asana work |

---

## Does Running `/meeting-state-compiler` Run the Entire Suite?

**Yes — automatically, in one shot.**

You do **not** need to run separate prep, extract, or verification commands. When you run `/meeting-state-compiler` (or `$meeting-state-compiler` in Codex), the agent automatically executes the full 4-step suite and hands you the finished, verified result:

1. **Prep** — Counts exact transcript words, adds line numbers (`L001`, `L002`...) if your file is a Zoom/Teams `.vtt`/`.srt` or plain text, and scans for `[inaudible]` / `[crosstalk]` gaps.
2. **Compile** — Builds the complete 3-part Meeting State Artifact (Human Brief + 13-Category Ledger + Agent Handoff).
3. **Verify** — Automatically runs a Python check confirming `≤25%` length, `100%` exact verbatim quotes on the exact cited line, all required sections, and zero contradictions.
4. **Auto-Repair** — If any check fails, fixes it once and re-verifies before returning your final output.

---

## Quick Start (3 Ways to Run It)

Use `/meeting-state-compiler` in **Claude Code**, **Antigravity**, and **T3 Code** (Claude backend).  
Use `$meeting-state-compiler` in **Codex** and **T3 Code** (Codex backend / `$` composer).  
*(Works identically in both Desktop/IDE and CLI.)*

### 1. Simplest run — paste a transcript right in chat
```text
/meeting-state-compiler
[00:00] Sarah: Let's lock the Q3 billing launch date today...
[00:24] Leo: Hold on — our payment gateway hits rate limits at 2x traffic...
```
**What happens:** Runs the full suite and **prints the final output right in chat** (no file created).

### 2. Run on a transcript file (`.txt`, `.md`, `.vtt`, `.srt`)
```text
/meeting-state-compiler ./meetings/q3_billing_sync.vtt
```
**What happens:** Runs the full suite, saves the final output right next to your transcript as **`./meetings/q3_billing_sync.state.md`**, and gives you a summary + link in chat.

### 3. Run bare (on a transcript already in your conversation)
```text
/meeting-state-compiler
```
**What happens:** If you already pasted or referenced a transcript earlier in the chat, it compiles that transcript immediately. If not, it asks you to paste one or give a file path.

---

## Where Your Output Goes

| How you run it | Where the output lands |
|---|---|
| **Pasted text in chat** | Printed **directly in chat** (no file saved) |
| **File path given** (e.g., `./calls/sync.vtt`) | Saved next to the file as **`./calls/sync.state.md`** |
| **Custom path** (`--out ./notes/summary.md` or *"save to ..."*) | Saved to **that exact path** |
| **Force chat output** (`--chat-only` or *"print in chat"*) | Printed **directly in chat** (no file saved) |
| **Workspace with profiles** (`for <profile-slug>`) | Saved inside `<active-workspace>/profiles/<slug>/runs/<run-id>/` |

> [!NOTE]
> Your original transcript file is **never modified**, and nothing is **ever written inside the skill folder**.

---

## Options & Flags

Every option is **optional** — leave them all off for the default full-suite run. You can write them either as flags or plain English:

| Flag (or Plain English) | Default | When to use it |
|---|---|---|
| `--out <path>` *(or "save to `<path>`")* | Chat (pasted) or `<name>.state.md` (file) | Save the final compiled markdown to a specific file path |
| `--chat-only` *(or "print in chat")* | Off | Read a transcript file from disk, but show the result only in chat without saving a file |
| `--max-ratio <N>` *(e.g., `--max-ratio 35`)* | `25` (`≤25%` of source words) | Raise the length ceiling for very short, dense calls (<1,500 words) or tighten it (e.g., `--max-ratio 15`) for long 60-minute rambling calls |
| `--no-scripts` *(or "text-only mode")* | Off (scripts run automatically) | Run pure text-only compilation without shell/Python scripts (useful in web/chat-only environments; word count is marked `[ESTIMATED]`) |
| `fresh` or `for <profile-slug>` | Only asked in profile-enabled workspaces | Run cleanly with no profile (`fresh`) or load a workspace profile read-only (`for acme`) |

### Examples with Options

```text
# Save to a specific folder
/meeting-state-compiler ./recordings/launch_sync.vtt --out ./docs/launch_state.md

# Very short 8-minute call where 25% is too tight — allow up to 35%
/meeting-state-compiler ./recordings/quick_standup.txt --max-ratio 35

# Read a file but just display the result in chat
/meeting-state-compiler ./recordings/partner_call.srt --chat-only

# Codex / T3 Code Codex composer
$meeting-state-compiler ./recordings/partner_call.vtt --out ./notes/partner_state.md
```

---

## What's Inside Your Final Output (3 Clear Parts)

Every run produces one clean markdown document organized for both humans and follow-up AI agents:

### Part A — `<90-Second` Human Brief *(read this first)*
1. **Meeting Identity & Attendees** — Title, date, strategic trigger, and each person's transcript-grounded role/authority.
2. **Goals & Alignment Delta** — Explicit agenda goals, unspoken implicit goals (`[INFERRED FROM "..."]`), mid-call goal pivots, where the room converged vs. where people are silently talking past each other, and what breaks if ignored.
3. **Key Takeaways** — The 3–5 highest-leverage shifts someone who missed the call must know.
4. **Signal-Ranked Topics** — Topics ranked highest-to-lowest by **true importance** (`Tier 1 Critical` -> `Tier 3 Supporting`), each stating **Why it matters** and how it links to goals/decisions.

### Part B — Complete State Ledger *(zero lost details)*
5. **Decisions & Reversals (`D#`)** — Explicitly tagged `Finalized`, `Tentative-Conditional`, or `Reversed Mid-Call` (showing what replaced what).
6. **Rejected Alternatives (`X#`)** — Dead ideas + exact reason they were ruled out so nobody re-litigates them.
7. **Action Items (`A#`)** — Deliverable, Owner (or `[UNSPECIFIED]`), Deadline (or `[UNSPECIFIED]`), Dependencies, Consumer, and Definition of Done.
8. **Implicit Commitments (`IC#`)** — Casual promises (*"I'll ping legal tonight"*) with speaker, line, and quote.
9. **Risks, Blockers & Constraints (`R#`)** — Technical, legal, budget, timeline, or resource constraints + mitigation (or `[UNSPECIFIED]`).
10. **Unresolved Tensions (`U#`)** — Active disagreements marked `Resolved`, `Tabled`, or `Left Raw`.
11. **Open Questions & Parking Lot (`Q#`)** — Unanswered questions, who needs to answer them, and what they block.
12. **Hard Data, Metrics & Artifacts (`F#`)** — Exact `$`, `%`, dates, SLAs, error codes, PRs, docs, customer names, and tools.
13. **Discarded Noise Log (`NL#`)** — One-line log of excluded small talk, audio checks, status theater, and tangents — proving every cut was deliberate, not a missed detail.

### Part C — Downstream Agent Handoff *(zero-transcript execution)*
- **14.1 Delta Summary** (`Before -> After` state changes)
- **14.2 Machine-Readable Dependency Graph** (`A1 --[blocks]--> A2`, `D4 --[reverses]--> D1`)
- **14.3 Ambiguity & Clarification Queue** (every `[UNSPECIFIED]` item or open question to ask a human before acting)
- **14.4 Authority & Ownership Map** (who owns each approval gate)
- **14.5 Unstated Constraints & Guardrails** (passing `"DO NOT / NEVER"` rules with their exact conditions)
- **14.6 Next-Step Triggers** (requested PRDs, Linear/Asana/Plane tickets, agendas — marked `Ready Now` ONLY if zero blockers exist in `14.3`)
- **14.7 Confidence & Audit Flags** (exact `[inaudible]`, `[crosstalk]`, and conflicting-number audit)
- **Final Verification Audit (`C1`–`C8`)** — Exact PASS/FAIL receipt against the run's Done Contract.

---

## Miniature Before -> After Example

**Raw messy transcript snippet:**
> `L020` Sarah: Tentative plan is launching the new billing portal to all 500K users next Tuesday, Oct 8.  
> `L045–L066` *(20 turns debating dark navy vs. forest green email header colors)*  
> `L068` Leo: Quick warning — our `invoice-sync` worker hits 92% memory under 2x traffic and will crash checkout if all 500K users get emailed at once.  
> `L075` Sarah: Reversing the 100% Tuesday blast — 10% canary Oct 8, 100% Oct 11 gated on `<150ms` latency and `<60%` worker memory.  
> `L084` Sarah: Somebody needs to update the support help-center FAQ (`ERR_CARD_901`) before Tuesday.  
> `L088` Leo: NEVER run `migrate_ledgers.py` during business hours — it locks the billing table.

**Compiled output snippet:**
- **Topic #1 (Tier 1, S=24):** `invoice-sync` OOM cliff (`L068`) ranked #1 despite taking only 2 lines; 20-turn color debate cut completely and logged as `NL3 (L045–L066): Email header colors — Bikeshedding`.
- **Decision `D1` (`Reversed Mid-Call`):** 500K Oct 8 blast -> **overridden by `D2` (`Finalized`, `Reverses: D1`):** 10% canary Oct 8, 100% Oct 11 (`<150ms` latency, `<60%` mem) `(Sarah, L075: "10% canary Oct 8")`.
- **Action `A3`:** Update support FAQ (`ERR_CARD_901`); **Owner: `[UNSPECIFIED]`**; Due: pre-Oct 8 `(Sarah, L084: "update the support help-center FAQ")` -> automatically queued in **14.3 Clarification Queue** so no agent invents an owner.
- **Guardrail `GR1` (`14.5`):** NEVER run `migrate_ledgers.py` during business hours (locks billing table) `(Leo, L088: "locks the billing table")`.

---

## Practical Tips

- **Supported formats:** `.txt`, `.md`, `.vtt` (Zoom, Teams, Google Meet), `.srt`, or raw pasted text (UTF-8 BOM exports handled automatically).
- **Best model choice:** Use a **frontier reasoning model** for highest accuracy (`98.9%+` recall, `100%` exact quotes, `0` silent drops). If using a smaller/faster model, always keep default Mode 1 verification on (don't use `--no-scripts`).
- **Short meetings (<1,500 words):** A full 13-category + handoff compilation has an irreducible floor of ~600–900 words, so pass `--max-ratio 35` or `--max-ratio 45` on very short transcripts.
- **Automated activation:** You don't even have to type the slash command if you prefer natural language — asking *"compile this meeting transcript into decisions, actions, and an agent handoff"* automatically activates the skill on all four surfaces.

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

### Pinned install (`v1.0.1` symlinked across all surfaces)
```sh
V=meeting-state-compiler-v1.0.1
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
python3 -B -c "import ast, sys; [ast.parse(open(p, encoding='utf-8').read(), filename=p) for p in sys.argv[1:]]" \
  "$R/meeting-state-compiler/scripts/prep_transcript.py" \
  "$R/meeting-state-compiler/scripts/verify_compilation.py" \
  && echo "PASS scripts syntax valid (zero-write AST check)" || echo "FAIL scripts syntax"
```

---

## Technical Reference & Direct CLI Usage

<details>
<summary>Direct CLI Helper Flags (for scripts, CI, or manual verification)</summary>

Both helpers require only **Python 3.9+ standard library** (zero `pip` dependencies). Always pass `-B` to keep the skill directory free of `__pycache__` files.

```sh
SKILL_DIR=~/.local/share/agent-skills/skills-for-agents/current/meeting-state-compiler
```

#### 1. `scripts/prep_transcript.py`
Pre-flight word-budget calculator, defect scanner, and `.vtt`/`.srt`/raw-text normalizer.

| Argument / Flag | Required | Description |
|---|---|---|
| `<input>` | Yes | Path to `.txt`, `.md`, `.vtt`, or `.srt` transcript, or `-` to read from stdin |
| `--out-normalized <path>` | No | Write an `L001 [MM:SS] ...` normalized copy here if input lacks `L###` prefixes (or when reading stdin) |

**Outputs:** JSON to stdout (`format_detected`, `turn_count`, `source_words`, `target_cap_21pct`, `hard_cap_25pct`, `defect_marker_lines`, `compile_target_path`). Exit `0` on success, `2` on missing/empty input.

```sh
python3 -B "$SKILL_DIR/scripts/prep_transcript.py" \
  ./call_recording.vtt --out-normalized /tmp/call_lined.txt
```

#### 2. `scripts/verify_compilation.py`
Deterministic post-flight linter checking all 10 verifiable invariants.

| Argument / Flag | Required | Description |
|---|---|---|
| `<transcript>` | Yes | Path to the `L###`-lined transcript file |
| `<output>` | Yes | Path to the compiled markdown output file |
| `--max-ratio <float>` | No | Raw `wc -w` compression ceiling percentage (default: `25.0`) |

**Checks enforced:** raw `wc -w ≤ max-ratio`, minimum quote count, `100%` exact-line & speaker verbatim quote matching (banning `...` splices and `\$` escapes), `0` quoteless citations, `22/22` required headings, `0` premature Phase 0 verdicts, anti-cramming check, `14.3`/`14.6` Ready-vs-Blocked consistency, literal `[inaudible]`/`[crosstalk]` defect coverage in `14.7`, and `0` exemplar-bleed sentinels.

**Exit codes:** `0` = all 10 checks PASS; `1` = one or more checks FAIL (prints exact failure JSON for targeted repair); `2` = missing input file.

```sh
python3 -B "$SKILL_DIR/scripts/verify_compilation.py" \
  /tmp/call_lined.txt ./call_recording.state.md --max-ratio 25.0
```

</details>

<details>
<summary>Scoring Rubric, 5-Signal Sweep & Empirical Benchmark Scorecard</summary>

- **Quantitative Signal-Ranking Rubric (`S = GL + SC + BR + BP + UR`, max `25`):** Scores every Topic/Sub-Topic `0–5` on Goal Leverage (`GL`), State-Change Magnitude (`SC`), Blast Radius (`BR`), Blocking Power (`BP`), and Unresolved Risk (`UR`). Tiers: `Tier 1 Critical (18–25)`, `Tier 2 High (12–17)`, `Tier 3 Supporting (6–11)`, `EXCLUDE (0–5 -> Section 13 Noise Log)`. Airtime is never a scoring input.
- **5-Signal Sweep:** (A) Mid-call reversals & goal pivots, (B) Unowned tasks (`Owner: [UNSPECIFIED]`), soft promises (`IC#`), & quiet dissent (`U#`), (C) Passing `"DO NOT / NEVER"` guardrails (`GR#`), (D) Decision-relevant hard metrics & artifacts (`F#`), (E) Literal `[inaudible]`/`[crosstalk]`/`[muffled]`/`[unclear]` defect audit (`14.7`).
- **Benchmark Validation (24 blind runs across 3 adversarial transcripts, `11,752` words, `90` planted needles, `36%–54%` filler):**
  - **Frontier reasoning tier (Mode 1 verified):** `98.9%–100%` needle recall (`30/30` on live Mode 1 E2E), `100.0%` exact-line & speaker verbatim quote grounding, `0.00%` noise leakage (`16/16` traps logged), `0` silent drops, `24.73%` raw `wc -w` (`23.7%` lexical), `3/3 PASS` `<90s` human alignment.
  - **Small / fast non-thinking tier (`flash_lite`):** `83.3%` needle recall, `0.00%` noise leakage, `0` quoteless citations — requires Mode 1 verification (`verify_compilation.py`) to catch verbosity (`43%–59%`) and fabrication risk.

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

- [`SKILL.md`](SKILL.md) — Skill definition (`v1.0.1`), default full-suite workflow, output routing & options
- [`references/compiler-spec.md`](references/compiler-spec.md) — Full compilation specification, rubric, word budgets & unrelated exemplar
- [`scripts/prep_transcript.py`](scripts/prep_transcript.py) — Pre-flight word-budget calculator, defect scanner & `.vtt`/`.srt`/BOM -> `L###` normalizer
- [`scripts/verify_compilation.py`](scripts/verify_compilation.py) — Deterministic post-flight verifier (`wc -w`, exact-line quotes, headings, handoff consistency, exemplar guard)
- [`agents/openai.yaml`](agents/openai.yaml) — Codex invocation policy (`allow_implicit_invocation: true`)
