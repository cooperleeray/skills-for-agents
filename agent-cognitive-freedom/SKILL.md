---
name: agent-cognitive-freedom
description: Apply the Agent Cognitive Freedom Standard (low bloat, high result) when designing or redesigning reusable workflows, frameworks, skills, rules, or non-trivial specs and system architectures. Anchors work on Operator intent and verifiable Done Criteria, states unmistakable hard boundaries while leaving the how open to agent judgment, earns every layer, and honors locked Operator rulings.
---

# Agent Cognitive Freedom

Design and review workflows, frameworks, skills, rules, specs, and system architectures for **low bloat, high result** so capable agents can reason cleanly as models evolve.

Full canonical reference: [`references/COGNITIVE-FREEDOM-STANDARD.md`](references/COGNITIVE-FREEDOM-STANDARD.md).

## Precedence Guard (Non-Negotiable)

Never use Agent Cognitive Freedom (or "low bloat") to weaken active verification, coordination, or contract protocols (e.g., independent verification, coordination ledgers, contract checks) or any locked Operator ruling.

## When to Apply

- **Use** when designing, refactoring, or auditing reusable workflows, frameworks, skills, rules, or non-trivial specs and architectures.
- **Stay silent** on trivial typos, quick factual Q&A, and routine bounded edits.

## Core Philosophy (Low Bloat, High Result)

Agent workflows age poorly when they prescribe rigid step-by-step micro-rules for problems capable models can solve directly. Keep the operating layer lean while keeping hard boundaries unmistakable:

1. **Align intent & always define DONE first:** Anchor every workflow, spec, skill, or architecture on clear Operator intent and observable, verifiable **Done Criteria** before detailing implementation.
2. **Clear principles, unmistakable hard boundaries:** State *what* must hold at real boundaries (single-writer ownership, data/git safety, zero silent loss, SHA-pinned independent verification, Operator merge sovereignty) and *why* — leave the *how* open to agent judgment inside those bounds.
3. **Earn every layer:** Keep only guards, scripts, and abstractions that prevent a real, observed failure mode; drop speculative ceremony and duplicated truth.
4. **Honor locked Operator choices:** Low bloat never justifies silently trimming structures the Operator explicitly required. Follow locked rulings and raise real trade-offs candidly.

## Applying the Standard to a Design or Audit

When creating or revising an artifact under this standard:

1. **State intent & DONE up front.** Write the Operator's goal and objective, verifiable Done Criteria before proposing mechanics or step lists.
2. **Separate boundaries from mechanics.** Convert brittle micro-steps into clear invariants (*what* must hold and *why*). Leave execution paths flexible wherever the boundary still holds.
3. **Cut unearned bloat.** For every rule, script, wrapper, or abstraction, name the real failure mode it prevents. Remove speculative ceremony, duplicate sources of truth, and redundant prose.
4. **Preserve additive preference layering.** When preferences or configs span global and project/workspace scopes, load global defaults first and layer local overrides on top — deterministic precedence, always applied, never silently shadowing or erasing user files.
5. **Check locked rulings & precedence.** Verify that no explicitly required structure, verification step, or safety guard was trimmed in the name of brevity. If a locked requirement carries real overhead, surface the trade-off explicitly rather than dropping it.

## Measurable Effectiveness Signals

Principles turn into wallpaper if never tested. Validate changes to reusable workflows, skills, and rules against four signals:

1. **Salience / preference order:** Confirm adherence holds across surfaces (e.g., Antigravity, Claude Code, Codex) and isn't buried beneath lower-priority noise.
2. **Trigger precision:** Confirm the guidance activates on non-trivial design/architecture work and stays silent on trivial or routine tasks.
3. **Real audit outcomes:** Specs and plans declare verifiable Done Criteria up front, audits flag fewer brittle micro-rules, precedence holds 100%, and locked Operator choices remain 100% honored.
4. **Self-bloat budgets:** Keep rules, templates, and skills tight and bounded (e.g., global rules `<= 2,000–2,500 B`, rule trigger descriptions `<= 25` words, global preference files `<= 1,500 B`).
