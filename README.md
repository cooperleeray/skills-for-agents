# skills-for-agents

[![Claude Code](https://img.shields.io/badge/Claude_Code-supported-6B4FBB?style=flat-square)](https://docs.anthropic.com)
[![Codex](https://img.shields.io/badge/Codex-supported-10A37F?style=flat-square)](https://openai.com)
[![Antigravity](https://img.shields.io/badge/Antigravity-supported-4285F4?style=flat-square)](https://antigravity.google)
![Skills](https://img.shields.io/badge/skills-2-1F2937?style=flat-square)

Portable, self-contained agent skills for **Claude Code**, **Codex**, and **Antigravity**.  
Each skill lives in its own top-level folder with a `SKILL.md` definition, a dedicated `README.md`, and any supporting references or agent policies.

---

## Skills Index

| Skill | Purpose | Invocation | Claude Code / Antigravity | Codex | Files |
|---|---|---|---|---|---|
| **[`agent-cognitive-freedom`](agent-cognitive-freedom/README.md)** | Design & audit workflows, skills, rules, and specs for **low bloat, high result** (intent + DONE first, clear hard boundaries, earn every layer, honor locked rulings) | Auto + Manual | `/agent-cognitive-freedom` | `$agent-cognitive-freedom` | [`README.md`](agent-cognitive-freedom/README.md) · [`SKILL.md`](agent-cognitive-freedom/SKILL.md) · [`Standard`](agent-cognitive-freedom/references/COGNITIVE-FREEDOM-STANDARD.md) |
| **[`delusional`](delusional/README.md)** | Rewrite a prompt to aim **10x–100x higher** with a tame ceiling, lever, hard invariant, and proof bar — outputs the sharper prompt and stops | Manual only | `/delusional` | `$delusional` | [`README.md`](delusional/README.md) · [`SKILL.md`](delusional/SKILL.md) · [`openai.yaml`](delusional/agents/openai.yaml) |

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
└── delusional/
    ├── README.md                                      # Usage, openers, examples & install guide
    ├── SKILL.md                                       # Skill definition (manual-only)
    └── agents/
        └── openai.yaml                                # Codex explicit-only invocation policy
```

---

## Quick Install

Copy **all skills** from `main` into your tool in one line (rerun to update):

**Claude Code** (`~/.claude/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && for s in agent-cognitive-freedom delusional; do rm -rf ~/.claude/skills/"$s" && cp -R "$t/$s" ~/.claude/skills/; done && rm -rf "$t"
```

**Codex** (`~/.agents/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && for s in agent-cognitive-freedom delusional; do rm -rf ~/.agents/skills/"$s" && cp -R "$t/$s" ~/.agents/skills/; done && rm -rf "$t"
```

**Antigravity** (`~/.gemini/config/skills`)
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && for s in agent-cognitive-freedom delusional; do rm -rf ~/.gemini/config/skills/"$s" && cp -R "$t/$s" ~/.gemini/config/skills/; done && rm -rf "$t"
```

> [!TIP]
> Prefer installing a single skill? Each skill's own `README.md` includes dedicated single-skill install one-liners. Start a new agent session after installing or updating.

---

## Pinned Install (Symlinked Across All Tools)

Keep one clean checkout under `~/.local/share/agent-skills/skills-for-agents` and symlink every tool to `current` so upgrades and rollbacks are atomic:

```sh
V=main   # or pin to a release tag (e.g. v1.1.0 once tagged)
B=~/.local/share/agent-skills/skills-for-agents
git clone --branch "$V" --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$B/$V"
ln -sfn "$V" "$B/current"
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d"
  for s in agent-cognitive-freedom delusional; do
    ln -sfn "$B/current/$s" "$d/$s"
  done
done
```

- **Upgrade:** clone the new tag into `$B/$NEW_V` and flip `ln -sfn "$NEW_V" "$B/current"`.
- **Roll back:** flip `current` back to any previous directory under `$B/`.
- **Verify:** check each skill's `Check the install` snippet in its `README.md`.

---

## Tool Compatibility

| Tool | Skills Directory | Explicit Invocation | Implicit Invocation Opt-Out |
|---|---|---|---|
| **Claude Code** | `~/.claude/skills/<skill>` | `/<skill>` at start of message | `disable-model-invocation: true` in `SKILL.md` |
| **Antigravity** | `~/.gemini/config/skills/<skill>` (also reads `~/.agents/skills`) | `/<skill>` at start of message | `disable-model-invocation: true` in `SKILL.md` |
| **Codex** | `~/.agents/skills/<skill>` | `$<skill>` anywhere in message | `policy.allow_implicit_invocation: false` in `agents/openai.yaml` |

---

## Adding a Skill

1. Create a top-level directory `<skill-name>/` matching the `name:` field in `<skill-name>/SKILL.md`.
2. Add `<skill-name>/README.md` with a `[← Back to skills-for-agents](../README.md)` breadcrumb, invocation table, examples, and install snippet.
3. If the skill must be manual-only, set `disable-model-invocation: true` in `SKILL.md` **and** `policy.allow_implicit_invocation: false` in `<skill-name>/agents/openai.yaml`.
4. Register the skill in the **Skills Index**, **Skill Highlights**, **Repository Layout**, and install loops in this root `README.md`.
