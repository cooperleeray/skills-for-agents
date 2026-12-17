[← Back to skills-for-agents](../README.md)

# agent-cognitive-freedom

Applies the **Agent Cognitive Freedom Standard** — a **low bloat, high result** design discipline for reusable workflows, frameworks, skills, rules, specs, and system architectures.

Instead of choking capable agents with rigid step-by-step micro-rules, it anchors work on **Operator intent** and **verifiable Done Criteria**, makes **hard boundaries unmistakable**, **earns every layer**, and **honors locked Operator choices**.

> [!IMPORTANT]
> **Precedence Guard (Non-Negotiable):** Never use Agent Cognitive Freedom (or "low bloat") to weaken active verification, coordination, or contract protocols or any locked Operator ruling.

## Invoke it

| Tool | Manual Command | Automatic Activation |
|---|---|---|
| **Claude Code** (CLI & desktop) | `/agent-cognitive-freedom <prompt>` | Activates automatically on workflow, skill, rule, or architecture design prompts |
| **Antigravity** (CLI & desktop) | `/agent-cognitive-freedom <prompt>` | Activates automatically via model decision on non-trivial design prompts |
| **Codex** (CLI & desktop) | `$agent-cognitive-freedom <prompt>` | Activates automatically when designing reusable workflows, skills, or specs |

It stays silent on trivial typos, quick Q&A, and routine bounded edits.

## Core Philosophy

1. **Align intent & always define DONE first** — Anchor every workflow, spec, skill, or architecture on clear Operator intent and observable, verifiable **Done Criteria** before detailing implementation.
2. **Clear principles, unmistakable hard boundaries** — State *what* must hold at real boundaries (single-writer ownership, data/git safety, zero silent loss, SHA-pinned independent verification, Operator merge sovereignty) and *why* — leave the *how* open to agent judgment inside those bounds.
3. **Earn every layer** — Keep only guards, scripts, and abstractions that prevent a real, observed failure mode; drop speculative ceremony and duplicated truth.
4. **Honor locked Operator choices** — Low bloat never justifies silently trimming structures the Operator explicitly required. Follow locked rulings and raise real trade-offs candidly.

## How it works

When invoked (manually or automatically) on a design or refactor:

1. **Anchors intent & Done Criteria** before proposing implementation steps.
2. **Separates hard boundaries from execution mechanics**, replacing brittle micro-rules with clear invariants and rationale.
3. **Audits every layer** so only guards and abstractions that prevent real failure modes survive.
4. **Preserves additive preference layering** (global base + local workspace overrides without silent shadowing or erasure).
5. **Enforces precedence** so safety, verification, and locked Operator rulings are never weakened.

## Example

You type:

```
/agent-cognitive-freedom review our deployment skill — it's 450 lines of rigid shell instructions and breaks every time a CLI flag changes
```

What the skill drives the agent to produce:

1. **Intent & Done Criteria**: Zero-downtime release to staging/prod verified by healthcheck + rollback drill; skill stays under strict size budget.
2. **Hard boundaries kept**: Never deploy dirty git trees, never skip staging verification, require explicit Operator confirmation before prod cutover.
3. **Micro-rules cut**: Drops 300+ lines of fragile step-by-step flag recipes and duplicated docs; leaves command composition to the agent inside the hard boundaries.
4. **Locked choices preserved**: Keeps the team's required audit log format and post-deploy smoke test intact, flagging any trade-offs candidly.

## Standard Reference & Effectiveness Signals

The full canonical specification — including the **Additive Preferences Cascade** invariants, cross-surface sync budgets, and the **4 Measurable Effectiveness Signals** (salience sensitivity, trigger precision, real audit outcomes, and hard self-bloat budgets) — is included verbatim in:

- [`references/COGNITIVE-FREEDOM-STANDARD.md`](references/COGNITIVE-FREEDOM-STANDARD.md) *(preserved verbatim from `workflow-standard` `v1.0.2`; companion links inside the verbatim doc refer to sibling files in `workflow-standard`)*

## Quick install (one line per tool)

Copies the latest skill from GitHub into one tool. Rerun the same line to update.

**Claude Code**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/agent-cognitive-freedom && cp -R "$t/agent-cognitive-freedom" ~/.claude/skills/ && rm -rf "$t"
```

**Codex**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && rm -rf ~/.agents/skills/agent-cognitive-freedom && cp -R "$t/agent-cognitive-freedom" ~/.agents/skills/ && rm -rf "$t"
```

**Antigravity**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && rm -rf ~/.gemini/config/skills/agent-cognitive-freedom && cp -R "$t/agent-cognitive-freedom" ~/.gemini/config/skills/ && rm -rf "$t"
```

Start a new agent session afterwards.

## Install (pinned to a release)

```sh
V=main
B=~/.local/share/agent-skills/skills-for-agents
git clone --branch $V --depth 1 https://github.com/cooperleeray/skills-for-agents.git $B/$V
ln -sfn $V $B/current
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && ln -sfn "$B/current/agent-cognitive-freedom" "$d/agent-cognitive-freedom"
done
```

> [!TIP]
> Replace `V=main` with a tagged release (e.g., `V=v1.1.0`) once tagged to pin your installation to an immutable release.

## Check the install

```sh
R=~/.local/share/agent-skills/skills-for-agents/current
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  [ "$(readlink -f "$d/agent-cognitive-freedom")" = "$(readlink -f "$R/agent-cognitive-freedom")" ] && echo "PASS $d/agent-cognitive-freedom" || echo "FAIL $d/agent-cognitive-freedom"
done
[ -f "$R/agent-cognitive-freedom/SKILL.md" ] && echo "PASS SKILL.md present" || echo "FAIL SKILL.md missing"
[ -f "$R/agent-cognitive-freedom/references/COGNITIVE-FREEDOM-STANDARD.md" ] && echo "PASS standard reference present" || echo "FAIL standard reference missing"
```
