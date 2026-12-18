[← Back to skills-for-agents](../README.md)

# meeting-state-compiler

![Version](https://img.shields.io/badge/version-v1.0.0-1F2937?style=flat-square)
[![Claude Code](https://img.shields.io/badge/Claude_Code-CLI_%26_Desktop-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-CLI_%26_Desktop-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-CLI_%26_IDE-4285F4?style=flat-square)](https://antigravity.google)
[![T3 Code](https://img.shields.io/badge/T3_Code-CLI_%26_Desktop-EC4899?style=flat-square)](https://t3.codes)

A self-verifying **Meeting State-Compiler** skill (`v1.0.0`) that compiles messy meeting transcripts (`.txt`, `.md`, `.vtt`, `.srt`, or pasted call notes) into a high-leverage, zero-duplication **State & Alignment Artifact**:

- **For humans (`<90s` scan):** Immediate plain-English clarity on explicit/implicit goals, mid-call reversals, signal-ranked priorities (ranked by true stakes, never airtime), silent misalignments, and exact ownership.
- **For downstream agents (zero-transcript execution):** A machine-readable dependency graph, ambiguity & clarification queue, authority map, passing "DO NOT" guardrails, and next-step triggers executable without reopening the raw transcript.
- **Deterministic verification built in:** Ships zero-dependency Python 3 pre-flight (`prep_transcript.py`) and post-flight (`verify_compilation.py`) CLI helpers that enforce exact `wc -w ≤ 25%` compression, `100%` character-exact quote-on-line grounding, `22/22` required schema headings, and `14.3`/`14.6` handoff consistency.

> [!IMPORTANT]
> **Zero-Pollution Invariant:** The skill directory stays 100% read-only and profile-agnostic. Normalized working copies and compiled artifacts are always written to your active workspace (or active profile run folder), never inside the skill folder.

---

## Invoke it

Compatible with both **Desktop/IDE** and **CLI** across all four surfaces:

| Surface (Desktop & CLI) | Manual Command | Automatic Activation |
|---|---|---|
| **Claude Code** (`claude` CLI & Desktop) | `/meeting-state-compiler <transcript path or paste>` | Activates automatically when compiling meeting transcripts into decisions, actions, alignment briefs, or handoff specs |
| **Antigravity** (`agy` CLI & IDE) | `/meeting-state-compiler <transcript path or paste>` | Activates automatically via model decision on transcript extraction & meeting-compilation requests |
| **Codex** (`codex` CLI & Desktop) | `$meeting-state-compiler <transcript path or paste>` | Activates automatically (`agents/openai.yaml`: `allow_implicit_invocation: true`) |
| **T3 Code** (`t3code` CLI & Desktop/Web) | `/meeting-state-compiler` (Claude Code backend) or `$meeting-state-compiler` (Codex backend / `$` composer) | Inherits native skill discovery from the active provider (`~/.claude/skills` or `~/.agents/skills`) |

---

## Two Operating Modes

### Mode 1 — Tool-Verified Compilation (Default on CLI & Agentic Surfaces)
Whenever Python 3 shell access is available (zero third-party packages required):
1. **Pre-flight (`scripts/prep_transcript.py`):** Measures exact `source_words`, computes `21%` target / `25%` hard ceilings, pre-scans all `[inaudible]` / `[crosstalk]` / `[muffled]` / `[unclear]` markers, and normalizes `.vtt`, `.srt`, or unnumbered speaker text into a clean `L###`-prefixed working copy in your scratch/run folder.
2. **Compile (`references/compiler-spec.md`):** Executes Phase 0 Done-Contract, Part A (`<90s` Human Alignment Brief), Part B (13-Category Canonical State Registry), Part C (7-Block Downstream Agent Handoff), and Final Gate Audit.
3. **Post-flight (`scripts/verify_compilation.py`):** Deterministically verifies exact raw `wc -w ≤ 25%`, `100%` exact-line and speaker verbatim quote grounding, `0` quoteless citations, `0` space-cramming, `0` premature Phase 0 verdicts, `22/22` required headings, literal defect coverage, `14.3`/`14.6` Ready-vs-Blocked consistency, and `0` exemplar bleed.
4. **Targeted repair (max 1 pass):** If verification exits `1`, the agent repairs ONLY the flagged failures and re-runs `verify_compilation.py`.

### Mode 2 — Text-Only / Copy-Paste Compilation (No Shell Available)
Loads [`references/compiler-spec.md`](references/compiler-spec.md) directly, applies the conservative `output_lines * 10.5` estimator, and labels `C7` honestly as `[ESTIMATED — verify via wc -w]`.

---

## Direct CLI Helper Usage

Both scripts are standalone Python 3 stdlib tools you can also call directly from any terminal or CI pipeline:

```sh
SKILL_DIR=~/.local/share/agent-skills/skills-for-agents/current/meeting-state-compiler
# (Or point SKILL_DIR to ~/.claude/skills/meeting-state-compiler, ~/.agents/skills/meeting-state-compiler, or ~/.gemini/config/skills/meeting-state-compiler)

# 1. Pre-flight: exact word budgets + VTT/SRT -> L### normalization (supports '-' for stdin)
python3 -B "$SKILL_DIR/scripts/prep_transcript.py" \
  ./call_recording.vtt --out-normalized ./scratch/call_lined.txt

# 2. Post-flight: deterministic verification (exits 0 on PASS, 1 on FAIL)
python3 -B "$SKILL_DIR/scripts/verify_compilation.py" \
  ./scratch/call_lined.txt ./compiled_state.md
```

---

## Architecture & Invariants

1. **Phase 0 + Final Gate Done-Contract:** Locks transcript-specific budgets and risk traps before extraction, then verifies `C1`–`C8` against reality before returning.
2. **Quantitative Signal-Ranking Rubric (`S = GL + SC + BR + BP + UR`, max `25`):** Ranks Topics (`T#`) and Sub-Topics (`T#.#`) by Goal Leverage, State-Change Magnitude, Blast Radius, Blocking Power, and Unresolved Risk — **never airtime**. A 3-line production outage cliff scores `Tier 1 (22+)` while a 25-turn swag tangent is excluded to Section 13.
3. **5-Signal Sweep (Zero Silent Drops):** Actively sweeps for (A) mid-call reversals & goal pivots, (B) unowned `"someone needs to..."` tasks (`Owner: [UNSPECIFIED]`), soft promises (`IC#`), and quiet pushback (`U#`), (C) passing `"DO NOT / NEVER"` guardrails (`GR#`), (D) decision-relevant hard numbers/artifacts (`F#`), and (E) literal `[inaudible]`/`[crosstalk]` transcript defects (`14.7`).
4. **13 Canonical Categories + 7 Handoff Blocks (`14.1`–`14.7`):** DRY single-definition IDs (`G#`, `T#`, `D#`, `X#`, `A#`, `IC#`, `R#`, `U#`, `Q#`, `F#`, `GR#`, `NL#`) paired with plain-English Anti-Opacity rules so humans scan in `<90s` and downstream agents execute without reopening the transcript.
5. **100% Verbatim 3–6 Word Provenance:** Every substantive item cites `(Speaker, L###: "3-6 exact consecutive words")` — zero paraphrasing, zero `...` splicing, zero quoteless citations.

---

## Example

You type (Claude Code, Antigravity, or T3 Code with Claude backend — use `$meeting-state-compiler` in Codex or T3 Code Codex composer):

```text
/meeting-state-compiler compile ./transcripts/q1_pricing_review.vtt and save the state artifact to ./notes/q1_pricing_state.md
```

What happens:
1. `prep_transcript.py` normalizes the `.vtt` into `./notes/.prep/q1_pricing_lined.txt`, counts exact `source_words`, and flags `[crosstalk]`/`[inaudible]` lines.
2. The agent compiles the transcript into `./notes/q1_pricing_state.md`:
   - **Part A (`<90s` Brief):** Explicit/implicit goals, mid-call pivot, plain-English alignment delta, top takeaways, and `S`-ranked topics with `Why:` and typed `Links:`.
   - **Part B (Canonical Registry):** Finalized vs. Reversed decisions (`D#`), Rejected options (`X#`), Action Items with explicit `[UNSPECIFIED]` gaps (`A#`), Implicit Commitments (`IC#`), Risks (`R#`), Tensions (`U#`), Open Questions (`Q#`), Hard Data (`F#`), and one-line Discarded Noise Log (`NL#`).
   - **Part C (Agent Handoff):** `Before -> After` delta (`14.1`), typed dependency graph (`14.2`), clarification queue (`14.3`), authority map (`14.4`), passing guardrails (`14.5`), consistency-checked next-step triggers (`14.6`), and audio defect audit (`14.7`).
3. `verify_compilation.py` confirms `wc -w ≤ 25%`, `100%` exact-line verbatim quotes, `0` contradictions, and exits `0`.

---

## Empirical Validation Summary (`v1.0.0`)

Stress-tested across **24 blind runs** on 3 adversarial torture-test transcripts (`11,752` words, `90` planted ground-truth needles, `36%–54%` filler, mid-call reversals, buried 4-line blockers, `[inaudible]`/`[crosstalk]`, and passing guardrails) and independently audited:

- **Frontier reasoning tier:** `98.9%` planted-needle recall (`89/90`), `100.0%` exact-line verbatim quote grounding (`126/126`), `0.00%` noise leakage (`16/16` traps logged), `0` silent drops, `3/3 PASS` `<90s` human alignment, `23.7%` avg lexical compression (`25.7%` raw zero-tool -> cleared `≤25.0%` via Mode 1 verification).
- **Small / fast non-thinking tier (`flash_lite`):** `83.3%` needle recall, `0.00%` noise leakage, `0` quoteless citations — requires Mode 1's deterministic `verify_compilation.py` gate to catch verbosity (`43%–59%`) and fabrication risk.

---

## Quick install (one line per tool)

Copies `meeting-state-compiler` from GitHub into one tool. Rerun to update.

**Claude Code (CLI & Desktop — also discovered by T3 Code on Claude backend)**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/meeting-state-compiler && cp -R "$t/meeting-state-compiler" ~/.claude/skills/ && rm -rf "$t"
```

**Codex (CLI & Desktop — also discovered by T3 Code on Codex backend)**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && rm -rf ~/.agents/skills/meeting-state-compiler && cp -R "$t/meeting-state-compiler" ~/.agents/skills/ && rm -rf "$t"
```

**Antigravity (CLI & IDE)**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && rm -rf ~/.gemini/config/skills/meeting-state-compiler && cp -R "$t/meeting-state-compiler" ~/.gemini/config/skills/ && rm -rf "$t"
```

Start a new agent session afterwards.

## Install (pinned to `v1.0.0` across all surfaces)

Installs one clean checkout under `~/.local/share/agent-skills/skills-for-agents` and symlinks **Claude Code**, **Codex**, **Antigravity**, and **T3 Code** (via Claude/Codex skill roots) to `current`:

```sh
V=meeting-state-compiler-v1.0.0
B=~/.local/share/agent-skills/skills-for-agents
git clone --branch "$V" --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$B/$V"
ln -sfn "$V" "$B/current"
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && ln -sfn "$B/current/meeting-state-compiler" "$d/meeting-state-compiler"
done
```

## Check the install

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

## Files

- [`SKILL.md`](SKILL.md) — Skill definition (`v1.0.0`), Context-Lens gate, Mode 1/Mode 2 workflows
- [`references/compiler-spec.md`](references/compiler-spec.md) — Canonical `v4` compilation specification, rubric, budgets & exemplar
- [`scripts/prep_transcript.py`](scripts/prep_transcript.py) — Pre-flight word-budget calculator, defect scanner & `.vtt`/`.srt` -> `L###` normalizer
- [`scripts/verify_compilation.py`](scripts/verify_compilation.py) — Deterministic post-flight verifier (`wc -w`, verbatim quote-on-line, schema, handoff consistency, exemplar guard)
- [`agents/openai.yaml`](agents/openai.yaml) — Codex invocation policy (`allow_implicit_invocation: true`)
