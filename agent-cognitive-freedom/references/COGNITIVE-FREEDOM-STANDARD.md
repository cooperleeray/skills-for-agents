# Agent Cognitive Freedom Standard

> Canonical, stdlib-only design standard tracked inside `workflow-standard` (`v1.0.2`).
>
> **Canonical Rules:** [`rules/agent-cognitive-freedom.md`](../rules/agent-cognitive-freedom.md) · [`rules/independent-verification.md`](../rules/independent-verification.md) · [`rules/callable-skill-context-lens.md`](../rules/callable-skill-context-lens.md) · **Global Preferences Template:** [`templates/operator-preferences.md`](../templates/operator-preferences.md) · **Companion Guides:** [`guides/WORKFLOW-STANDARD-OPERATOR-GUIDE.md`](guides/WORKFLOW-STANDARD-OPERATOR-GUIDE.md) · [`USER-GUIDE.md`](USER-GUIDE.md)

---

## 1. Core Philosophy (Low Bloat, High Result)

Agent workflows age poorly when they prescribe rigid step-by-step micro-rules for problems capable models can solve directly. **Agent Cognitive Freedom by Design** keeps the operating layer lean while keeping hard boundaries unmistakable:

1. **Align intent & always define DONE first:** Anchor every workflow, spec, skill, or architecture on clear Operator intent and observable, verifiable **Done Criteria** before detailing implementation.
2. **Clear principles, unmistakable hard boundaries:** State *what* must hold at real boundaries (single-writer ownership, data/git safety, zero silent loss, SHA-pinned independent verification, Operator merge sovereignty) and *why* — leave the *how* open to agent judgment inside those bounds.
3. **Earn every layer:** Keep only guards, scripts, and abstractions that prevent a real, observed failure mode; drop speculative ceremony and duplicated truth.
4. **Honor locked Operator choices:** Low bloat never justifies silently trimming structures the Operator explicitly required. Follow locked rulings and raise real trade-offs candidly.

### Precedence Guard (Non-Negotiable)

> **Precedence:** Never use Agent Cognitive Freedom (or "low bloat") to weaken active verification, coordination, or contract protocols (`independent-verification.md`, `coordination-manager`, `dapiv`, `dapiv-contracts`) or any locked Operator ruling.

---

## 2. Canonical Footprint & Cross-Surface Spread

All tracked artifacts live in `workflow-standard` with zero non-stdlib dependencies and strict anti-bloat size budgets on the standard itself:

| Artifact | Repo Source | Live Surface Target | Hard Size Budget |
| --- | --- | --- | --- |
| **Antigravity Global Rules** | `rules/agent-cognitive-freedom.md`, `rules/independent-verification.md`, `rules/callable-skill-context-lens.md` | `~/.gemini/config/rules/<name>.md` (`trigger: model_decision`, exact bytes preserved when `paths` absent) | `agent-cognitive-freedom.md <= 2,000 B`; `independent-verification.md <= 2,500 B`; `callable-skill-context-lens.md <= 2,000 B`; `description <= 25` words each |
| **Claude Code Global Rules** | `rules/agent-cognitive-freedom.md`, `rules/independent-verification.md`, `rules/callable-skill-context-lens.md` | `~/.claude/rules/<name>.md` (keeps `paths` if declared; strips Antigravity-only `trigger`/`description` cleanly to body-only Markdown when absent) | `2,000 B` / `2,500 B` / `2,000 B` |
| **Codex CLI Marker Blocks** | `rules/agent-cognitive-freedom.md`, `rules/independent-verification.md`, `rules/callable-skill-context-lens.md` | `~/.codex/AGENTS.md` inside reversible repo-namespaced markers (`<!-- workflow-standard:<rule-id>:start --> ... <!-- workflow-standard:<rule-id>:end -->`, frontmatter stripped) | Preserves all user content outside markers byte-for-byte |
| **Global Operator Preferences** | `templates/operator-preferences.md` | `~/.config/workflow-standard/operator-preferences.md` (seeded via `--init-prefs` **only if missing**; mounted into local CLI sessions via `continuity.py launch-dirs`) | `<= 1,500` bytes |

### Opt-In Atomic Sync (`workflow_skills.py sync-rules`)

Deploy or preview rules across Antigravity, Claude Code, and Codex CLI atomically using `lib/atomic_io.py`:

```sh
# Preview without modifying disk
python3 scripts/workflow_skills.py sync-rules --source . --dry-run

# Sync canonical rules across Antigravity, Claude Code, and Codex CLI (+ seed preferences if missing)
./install.sh sync-rules --source . --init-prefs

# Read-only audit confirming zero drift or orphan rules (pass --extra-source <peer-repo> for co-owned suites)
./install.sh sync-rules --check --source .

# Cleanly remove only this repo's synced rules and Codex marker block
./install.sh sync-rules --source . --remove
```

---

## 3. Additive Preferences Cascade & Milestone Evaluation Protocol

### Three Hard Invariants for the Additive Preferences Cascade (Shipped in `v1.0.0` / `v1.0.1`)

Historically, docs phrased preferences as an `else` fallback (`references/PREFERENCES.md`, else `~/.config/workflow-standard/operator-preferences.md`), which allowed a generated workspace `PREFERENCES.md` to shadow global updates silently. As of `v1.0.0` (hardened in `v1.0.1`), workspace creation, retroactive upgrades, and `workflow-standard` skills enforce an **additive merge** governed by three invariants:

1. **Not conflicting (deterministic precedence):** Load `~/.config/workflow-standard/operator-preferences.md` as the global base, layer `<workspace>/references/PREFERENCES.md` on top (explicit workspace overrides win on direct conflict with transparent mention), and preserve the Precedence Guard above.
2. **Always applied (new and retroactive):** Baked into `workflow-standard` skills and the managed root Layer-0 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` block so both newly initialized and upgraded workspaces inherit global preference updates automatically.
3. **Never silently erased or omitted:** `<workspace>/references/PREFERENCES.md` stays strictly in `PRESERVED_PATHS` (SHA-256 verified untouched during workspace upgrades).

### Four Measurable Effectiveness Signals (Verified at `v1.0.0` & Repeated at Major Milestones)

Principles turn into wallpaper if never tested. The initial 4-part cross-surface evaluation passed during `v1.0.0` readiness (confirming top-slot salience in `operator-preferences.md`); re-verify these four lightweight signals at major milestones:

1. **Preference-Order / Salience Sensitivity (A/B Test):** Compare adherence when the Agent Cognitive Freedom bullet sits near the top vs. bottom of `operator-preferences.md` across at least two surfaces (e.g., Antigravity + Claude Code or Codex) on a non-trivial workflow-design prompt.
2. **Trigger Precision (`model_decision`):** Confirm `agent-cognitive-freedom.md` activates on reusable workflow, framework, skill, rule, and architecture design prompts while staying silent on trivial typos, quick Q&A, and routine bounded relays.
3. **Real Audit Outcomes:** Track whether specs/plans declare verifiable Done Criteria up front, adversarial audits flag fewer brittle micro-rules, Precedence holds 100% (zero skipped verifications), and locked Operator choices remain 100% honored.
4. **Hard Self-Bloat Budgets:** Verify `templates/operator-preferences.md <= 1,500 B`, `rules/agent-cognitive-freedom.md <= 2,000 B`, `rules/independent-verification.md <= 2,500 B`, and `rules/callable-skill-context-lens.md <= 2,000 B` (`description <= 25` words each).

---

## 4. Quick Read-Only Verification

```sh
wc -l -c rules/*.md templates/operator-preferences.md
python3 -B scripts/workflow_skills.py sync-rules --source . --dry-run --init-prefs --json
```
