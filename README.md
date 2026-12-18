# skills-for-agents

[![Claude Code](https://img.shields.io/badge/Claude_Code-supported-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-supported-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-supported-4285F4?style=flat-square)](https://antigravity.google)
[![T3 Code](https://img.shields.io/badge/T3_Code-supported-EC4899?style=flat-square)](https://t3.codes)
![Release](https://img.shields.io/badge/release-v1.1.0-1F2937?style=flat-square)
![Skills](https://img.shields.io/badge/skills-3-1F2937?style=flat-square)

Portable, self-contained agent skills for **Claude Code**, **Codex**, **Antigravity**, and **T3 Code** (Desktop/IDE & CLI).  
Each skill lives in its own top-level folder with a `SKILL.md` definition, a dedicated `README.md`, and any supporting references, helper scripts, or agent policies.

---

## Skills Index

| Skill | Purpose | Invocation | Claude Code / Antigravity | Codex | Files |
|---|---|---|---|---|---|
| **[`agent-cognitive-freedom`](agent-cognitive-freedom/README.md)** | Design & audit workflows, skills, rules, and specs for **low bloat, high result** (intent + DONE first, clear hard boundaries, earn every layer, honor locked rulings) | Auto + Manual | `/agent-cognitive-freedom` | `$agent-cognitive-freedom` | [`README.md`](agent-cognitive-freedom/README.md) · [`SKILL.md`](agent-cognitive-freedom/SKILL.md) · [`Standard`](agent-cognitive-freedom/references/COGNITIVE-FREEDOM-STANDARD.md) |
| **[`delusional`](delusional/README.md)** | Rewrite a prompt to aim **10x–100x higher** with a tame ceiling, lever, hard invariant, and proof bar — outputs the sharper prompt and stops | Manual only | `/delusional` | `$delusional` | [`README.md`](delusional/README.md) · [`SKILL.md`](delusional/SKILL.md) · [`openai.yaml`](delusional/agents/openai.yaml) |
| **[`meeting-state-compiler`](meeting-state-compiler/README.md)** (`v2.0.1`) | Turn messy meeting transcripts (`.txt`, `.md`, `.vtt`, `.srt`) into a verified **3-file Meeting Intelligence Suite** in one command: Executive Summary (`.summary.md`), standalone Master Document (`.master.md`), and machine-exact State Record (`.state.md`, `≤25%` length, `100%` verbatim quotes) | Auto + Manual | `/meeting-state-compiler` | `$meeting-state-compiler` | [`README.md`](meeting-state-compiler/README.md) · [`SKILL.md`](meeting-state-compiler/SKILL.md) · [`Specs`](meeting-state-compiler/references/) · [`Scripts`](meeting-state-compiler/scripts/) |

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

### [`meeting-state-compiler`](meeting-state-compiler/README.md) (`v2.0.1`)
> **One-command 3-artifact meeting intelligence suite for executives, teams, and downstream agents.**  
> Running `/meeting-state-compiler` (or `$meeting-state-compiler`) automatically compiles and verifies three synchronized markdown files from a single source of truth: a **45–60s Executive Summary** (`.summary.md`), a **standalone Master Meeting Document** with curated verbatim blockquotes (`.master.md`), and a **`≤25%` machine-exact Compiled State Record** (`.state.md`) with full 7-block agent handoff.

<details>
<summary>Quick peek — when to reach for it</summary>

- Turning raw Zoom/Teams/Otter `.vtt`/`.srt`/`.txt` transcripts into a 45–60s executive summary + standalone master document + agent-ready state record in one shot
- Extracting decisions, mid-call reversals, unowned `[UNSPECIFIED]` tasks, quiet dissent, and `"DO NOT"` guardrails with `100%` verbatim quote grounding across all files
- Giving downstream PRD, Linear, Plane, or Asana agents complete narrative + machine-graph context (`.master.md` + `.state.md`) without reopening the transcript

→ Full guide, 3-artifact matrix, flags, examples, and install steps in [`meeting-state-compiler/README.md`](meeting-state-compiler/README.md)  
→ Canonical specs in [`meeting-state-compiler/references/compiler-spec.md`](meeting-state-compiler/references/compiler-spec.md) and [`meeting-state-compiler/references/human-docs-spec.md`](meeting-state-compiler/references/human-docs-spec.md)

</details>

---

## Repository Layout

```text
skills-for-agents/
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
└── meeting-state-compiler/                            # v2.0.1 (3-artifact suite)
    ├── README.md                                      # Operator-first guide, 3-artifact matrix, flags & install
    ├── SKILL.md                                       # Skill definition (5-step compile-first pipeline)
    ├── agents/
    │   └── openai.yaml                                # Codex invocation policy
    ├── references/
    │   ├── compiler-spec.md                           # Artifact 1 (.state.md) canonical spec & rubric
    │   └── human-docs-spec.md                         # Artifacts 2 & 3 (.master.md & .summary.md) spec & parity rules
    └── scripts/
        ├── prep_transcript.py                         # Pre-flight word budget, defect scan & VTT/SRT normalizer
        └── verify_compilation.py                      # Post-flight deterministic verifier (.state.md + --master/--summary suite)
```

---

## Quick Install

Copy **all skills** from `main` into your tool in one line (rerun to update):

**Claude Code** (`~/.claude/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && for s in agent-cognitive-freedom delusional meeting-state-compiler; do rm -rf ~/.claude/skills/"$s" && cp -R "$t/$s" ~/.claude/skills/; done && rm -rf "$t"
```

**Codex** (`~/.agents/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && for s in agent-cognitive-freedom delusional meeting-state-compiler; do rm -rf ~/.agents/skills/"$s" && cp -R "$t/$s" ~/.agents/skills/; done && rm -rf "$t"
```

**Antigravity** (`~/.gemini/config/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && for s in agent-cognitive-freedom delusional meeting-state-compiler; do rm -rf ~/.gemini/config/skills/"$s" && cp -R "$t/$s" ~/.gemini/config/skills/; done && rm -rf "$t"
```

> [!NOTE]
> **T3 Code** (Desktop/Web & CLI) automatically discovers skills from whichever backend provider is active (`~/.claude/skills` for Claude Code sessions, `~/.agents/skills` for Codex sessions). Installing into those directories makes every skill available in T3 Code automatically.

> [!TIP]
> Prefer installing a single skill? Each skill's own `README.md` includes dedicated single-skill install one-liners. Start a new agent session after installing or updating.

---

## Pinned Install (Immutable GitHub Release Across All Tools — Recommended)

Install all skills directly from an immutable **GitHub release tag** (e.g., `v1.1.0`) as real directories inside each surface's native skills root:

```sh
V=v1.1.0
t=$(mktemp -d) && git clone -q --branch "$V" --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t"
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d"
  for s in agent-cognitive-freedom delusional meeting-state-compiler; do
    rm -rf "$d/$s" && cp -R "$t/$s" "$d/$s"
  done
done
rm -rf "$t"
```

> [!WARNING]
> **Do NOT symlink skills into `~/.local/share/` on Antigravity.** In workspace-scoped Antigravity sessions, `read_file` dereferences symlinks (`realpath`) before evaluating permissions; targets resolving inside `~/.local/share/` match a hardcoded system protection boundary and are denied. Installing real directories directly inside `~/.gemini/config/skills/`, `~/.agents/skills/`, and `~/.claude/skills/` from a pinned GitHub release tag works cleanly across every surface (Desktop/IDE & CLI).

- **Upgrade:** rerun the snippet with the new release tag (`V=v1.2.0`).
- **Roll back:** rerun the snippet with any prior release tag (`V=v1.1.0` or `V=meeting-state-compiler-v2.0.0`).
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
