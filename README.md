# skills-for-agents

[![Claude Code](https://img.shields.io/badge/Claude_Code-supported-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-supported-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-supported-4285F4?style=flat-square)](https://antigravity.google)
[![T3 Code](https://img.shields.io/badge/T3_Code-supported-EC4899?style=flat-square)](https://t3.codes)
![Release](https://img.shields.io/badge/release-v2.0.1-1F2937?style=flat-square)
![Skills](https://img.shields.io/badge/skills-3-1F2937?style=flat-square)

Portable, self-contained agent skills for **Claude Code**, **Codex**, **Antigravity**, and **T3 Code** (Desktop/IDE & CLI).  
Each skill lives in its own top-level folder with a `SKILL.md` definition, a dedicated `README.md`, and any supporting references, helper scripts, or agent policies.

---

## Skills Index

| Skill | Purpose | Invocation | Claude Code / Antigravity | Codex | Files |
|---|---|---|---|---|---|
| **[`agent-cognitive-freedom`](agent-cognitive-freedom/README.md)** | Design & audit workflows, skills, rules, and specs for **low bloat, high result** (intent + DONE first, clear hard boundaries, earn every layer, honor locked rulings) | Auto + Manual | `/agent-cognitive-freedom` | `$agent-cognitive-freedom` | [`README.md`](agent-cognitive-freedom/README.md) · [`SKILL.md`](agent-cognitive-freedom/SKILL.md) · [`Standard`](agent-cognitive-freedom/references/COGNITIVE-FREEDOM-STANDARD.md) |
| **[`delusional`](delusional/README.md)** | Rewrite a prompt to aim **10x–100x higher** with a tame ceiling, lever, hard invariant, and proof bar — outputs the sharper prompt and stops | Manual only | `/delusional` | `$delusional` | [`README.md`](delusional/README.md) · [`SKILL.md`](delusional/SKILL.md) · [`openai.yaml`](delusional/agents/openai.yaml) |
| **[`meeting-master`](meeting-master/README.md)** (`v1.0.1`) | Turn messy meeting transcripts (`.txt`, `.md`, `.vtt`, `.srt`) into a verified **3-file Meeting Intelligence Suite** via a Narrative-First two-engine pipeline: uncompressed human Master Record (`.master.md`), scaled Executive Brief with signature quotes (`.summary.md`), and decoupled `≤25%` Machine State Record (`.state.md`) | Auto + Manual | `/meeting-master` | `$meeting-master` | [`README.md`](meeting-master/README.md) · [`SKILL.md`](meeting-master/SKILL.md) · [`CHANGELOG.md`](meeting-master/CHANGELOG.md) · [`Specs`](meeting-master/references/) · [`Scripts`](meeting-master/scripts/) |

---

## Skill Highlights

### [`agent-cognitive-freedom`](agent-cognitive-freedom/README.md)
> **Design standard for lean, durable agent systems.**  
> Keeps workflows and architectures high-signal as models improve: anchor on Operator intent and observable Done Criteria first, draw unmistakable hard boundaries while leaving the *how* open, cut unearned ceremony, and never weaken active verification or locked Operator rulings.

<details>
<summary>Quick peek — when to reach for it</summary>

- Writing or refactoring a reusable skill, rule, workflow, or multi-step spec
- Auditing bloated agent instructions to separate hard invariants from brittle micro-rules
- Checking cross-surface preference layering and self-bloat budgets

→ Full guide, examples, and install steps in [`agent-cognitive-freedom/README.md`](agent-cognitive-freedom/README.md)  
→ Verbatim canonical specification in [`agent-cognitive-freedom/references/COGNITIVE-FREEDOM-STANDARD.md`](agent-cognitive-freedom/references/COGNITIVE-FREEDOM-STANDARD.md)

</details>

### [`delusional`](delusional/README.md)
> **Prompt amplifier with a guardrail and a proof bar.**  
> Adapted from [@poteto](https://x.com/poteto/status/2126754224843473374) (with thanks to [@sourcetms](https://vault.sourcetms.com/s/bAmkCfwaME)). Measures real baseline numbers, names the tame ceiling, proposes a 10x–100x lever, locks in a hard invariant and objective proof bar, prints the rewritten prompt, and stops so you decide whether to run it.

<details>
<summary>Quick peek — when to reach for it</summary>

- Turning "speed up X" into a 100x latency target with fixture parity and before/after benchmarks
- Turning "clean up Y" into radical subtraction with zero broken tests
- Raising the bar on phased plans, specs, bug-to-property-test sweeps, or invariant proofs

→ Full guide, openers, and examples in [`delusional/README.md`](delusional/README.md)

</details>

### [`meeting-master`](meeting-master/README.md) (`v1.0.1`)
> **Narrative-first, two-engine meeting intelligence suite for humans and downstream agents.**  
> Supersedes `meeting-state-compiler`. Running `/meeting-master` (or `$meeting-master`) first authors an uncompressed, human-grade **Master Meeting Record** (`.master.md`) and a scaled, quote-enriched **Executive Brief** (`.summary.md`) straight from the raw transcript — then runs a cleanly decoupled **Machine State Compiler** (`.state.md`, `≤25%`, 7-block agent handoff) with 5-signal catch-and-backfill and boundary-only verification.

<details>
<summary>Quick peek — when to reach for it</summary>

- Turning long Zoom/Teams/Google Meet/Otter `.vtt`/`.srt`/`.txt`/`.md` transcripts into an enjoyable, deeply reasoned Master Record + scaled Executive Brief with vivid verbatim quotes
- Capturing mid-call reversals, rejected alternatives, unowned `[UNSPECIFIED]` tasks, soft promises, quiet dissent, and `"DO NOT"` guardrails with `100%` exact quote grounding
- Giving downstream PRD, Linear, Plane, or Asana agents complete narrative + machine-graph context (`.master.md` + `.state.md`) without reopening the transcript

→ Full guide, 3-artifact matrix, flags, examples, and install steps in [`meeting-master/README.md`](meeting-master/README.md)  
→ Canonical specs in [`meeting-master/references/narrative-master-spec.md`](meeting-master/references/narrative-master-spec.md) and [`meeting-master/references/state-compiler-spec.md`](meeting-master/references/state-compiler-spec.md)

</details>

---

## Repository Layout

```text
skills-for-agents/
├── CHANGELOG.md                                       # Release changelog
├── README.md                                          # Root index (this file)
├── agent-cognitive-freedom/
│   ├── README.md                                      # Usage, examples & install guide
│   ├── SKILL.md                                       # Skill definition (auto + manual)
│   └── references/
│       └── COGNITIVE-FREEDOM-STANDARD.md              # Original canonical standard
├── delusional/
│   ├── README.md                                      # Usage, openers, examples & install guide
│   ├── SKILL.md                                       # Skill definition (manual-only)
│   └── agents/
│       └── openai.yaml                                # Codex explicit-only invocation policy
└── meeting-master/                                    # v1.0.1 (Narrative-first 3-artifact suite)
    ├── CHANGELOG.md                                   # Skill version history
    ├── README.md                                      # Operator guide, 3-artifact matrix, flags & install
    ├── SKILL.md                                       # Lean cognitive-freedom orchestrator (Pass 1 -> Pass 2 -> Verify)
    ├── agents/
    │   └── openai.yaml                                # Codex invocation policy
    ├── references/
    │   ├── narrative-master-spec.md                   # Engine 1: .master.md & .summary.md (loaded FIRST)
    │   └── state-compiler-spec.md                     # Engine 2: .state.md machine compiler & backfill (loaded SECOND)
    └── scripts/
        ├── prep_transcript.py                         # Pre-flight .md/VTT/SRT normalizer, scaled budgets & defect scan
        └── verify_suite.py                            # Boundary-only post-flight verifier (1 to 3 artifacts)
```

---

## Quick Install

Copy **all skills** from `main` into your tool in one line (rerun to update):

**Claude Code** (`~/.claude/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && for s in agent-cognitive-freedom delusional meeting-master; do rm -rf ~/.claude/skills/"$s" && cp -R "$t/$s" ~/.claude/skills/; done && rm -rf "$t"
```

**Codex** (`~/.agents/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && for s in agent-cognitive-freedom delusional meeting-master; do rm -rf ~/.agents/skills/"$s" && cp -R "$t/$s" ~/.agents/skills/; done && rm -rf "$t"
```

**Antigravity** (`~/.gemini/config/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && for s in agent-cognitive-freedom delusional meeting-master; do rm -rf ~/.gemini/config/skills/"$s" && cp -R "$t/$s" ~/.gemini/config/skills/; done && rm -rf "$t"
```

> [!NOTE]
> **T3 Code** (Desktop/Web & CLI) automatically discovers skills from whichever backend provider is active (`~/.claude/skills` for Claude Code sessions, `~/.agents/skills` for Codex sessions). Installing into those directories makes every skill available in T3 Code automatically.

> [!TIP]
> Prefer installing a single skill? Each skill's own `README.md` includes dedicated single-skill install one-liners. Start a new agent session after installing or updating.

---

## Pinned Install (Immutable GitHub Release Across All Tools — Recommended)

Install all skills directly from an immutable **GitHub release tag** (e.g., `v2.0.1`) as real directories inside each surface's native skills root:

```sh
V=v2.0.1
t=$(mktemp -d) && git clone -q --branch "$V" --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t"
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d"
  for s in agent-cognitive-freedom delusional meeting-master; do
    rm -rf "$d/$s" && cp -R "$t/$s" "$d/$s"
  done
done
rm -rf "$t"
```

> [!WARNING]
> **Do NOT symlink skills into `~/.local/share/` on Antigravity.** In workspace-scoped Antigravity sessions, `read_file` dereferences symlinks (`realpath`) before evaluating permissions; targets resolving inside `~/.local/share/` match a hardcoded system protection boundary and are denied. Installing real directories directly inside `~/.gemini/config/skills/`, `~/.agents/skills/`, and `~/.claude/skills/` from a pinned GitHub release tag works cleanly across every surface (Desktop/IDE & CLI).

- **Upgrade:** rerun the snippet with the new release tag (`V=v2.1.0`).
- **Roll back:** rerun the snippet with any prior release tag (`V=v2.0.0`, or `V=v1.1.0` for legacy `meeting-state-compiler`).
- **Verify:** check each skill's `Check the install` snippet in its `README.md`.

---

## Tool Compatibility

| Tool | Skills Directory | Explicit Invocation | Implicit Invocation Opt-Out |
|---|---|---|---|
| **Claude Code** (Desktop & `claude` CLI) | `~/.claude/skills/<skill>` | `/<skill>` at start of message | `disable-model-invocation: true` in `SKILL.md` |
| **Antigravity** (IDE & `agy` CLI) | `~/.gemini/config/skills/<skill>` (also reads `~/.agents/skills`) | `/<skill>` at start of message | `disable-model-invocation: true` in `SKILL.md` |
| **Codex** (Desktop & `codex` CLI) | `~/.agents/skills/<skill>` | `$<skill>` anywhere in message | `policy.allow_implicit_invocation: false` in `agents/openai.yaml` |
| **T3 Code** (Desktop/Web & `t3code` CLI) | Active provider root (`~/.claude/skills/<skill>` or `~/.agents/skills/<skill>`) | `/<skill>` (Claude backend) or `$<skill>` (Codex backend / `$` composer) | Inherits active provider policy |

---

## Adding a Skill

1. Create a top-level directory `<skill-name>/` matching the `name:` field in `<skill-name>/SKILL.md`.
2. Add `<skill-name>/README.md` with a `[← Back to skills-for-agents](../README.md)` breadcrumb, invocation table, examples, and install snippet.
3. If the skill must be manual-only, set `disable-model-invocation: true` in `SKILL.md` **and** `policy.allow_implicit_invocation: false` in `<skill-name>/agents/openai.yaml`.
4. Register the skill in the **Skills Index**, **Skill Highlights**, **Repository Layout**, and install loops in this root `README.md`.
