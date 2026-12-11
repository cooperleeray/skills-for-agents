<a href="https://x.com/poteto/status/2126754224843473374"><img src="https://pbs.twimg.com/profile_images/2093473719830315008/oo09g1Ov_400x400.jpg" alt="poteto" width="48" height="48" align="left"></a>

> **[@poteto](https://x.com/poteto/status/2126754224843473374)** on X
>
> - make this 100x faster
> - delete half the codebase without breaking anything
> - turn every bug we've ever fixed into a property test
> - find all implicit invariants, formally prove them or find counterexamples
>
> [View on X →](https://x.com/poteto/status/2126754224843473374)

This skill is adapted from [@poteto](https://x.com/poteto/status/2126754224843473374) from the X post above about "getting delusional" with your agents, as they continue to get more intelligent. and ty Thomas [@sourcetms](https://vault.sourcetms.com/s/bAmkCfwaME)

# skills-for-agents

Agent skills for Claude Code, Codex and Antigravity. Each skill is a folder with a `SKILL.md`.

## delusional

Rewrites a prompt so it aims 10x–100x higher, with a guardrail and a proof bar so the agent can't fake it. It **produces a better prompt and stops**. It does not run the prompt or apply the ideas to your work.

### Invoke it

| Tool | Command | Where in the message |
|---|---|---|
| Claude Code (CLI and desktop) | `/delusional <prompt>` | At the start |
| Antigravity (CLI and desktop) | `/delusional <prompt>` | At the start |
| Codex (CLI and desktop) | `$delusional <prompt>` | Anywhere |

It never starts on its own. Phrases like "aim higher", "10x this" or "use delusional" do nothing.

- Claude Code and Antigravity: `disable-model-invocation: true` in `SKILL.md`.
- Codex ignores that key, so `delusional/agents/openai.yaml` sets `policy.allow_implicit_invocation: false`.

With no prompt after the command, it rewrites the last prompt you wrote, or asks for one.

### How it works

1. Reads enough of your repo or context to put real numbers on the baseline (latency, line count, test count).
2. Lists four points:
   - **Tame ceiling**: the modest result the original prompt would settle for.
   - **Lever**: the 10x–100x version, with a number.
   - **Hard invariant**: the rule the agent may not break to hit the target.
   - **Proof bar**: the check that shows it worked.
3. Gives the rewritten prompt in a code block.
4. Stops. You review it, edit it, and send it yourself.

### Example

You type:

```
/delusional speed up the search endpoint
```

You get:

1. **Tame ceiling**: add an index or a cache and shave 20–30% off p50.
2. **Lever**: p95 from 800 ms to under 8 ms, so no database round trip on the hot path.
3. **Hard invariant**: identical results, same order, for every query in the fixture set.
4. **Proof bar**: benchmark before and after (p50/p95/p99 over 10,000 queries) plus a fixture diff with zero changes.

```
Make the search endpoint 100x faster: p95 from ~800 ms to under 8 ms.
You may not change results: ... Done means: ... If 100x isn't reachable, ...
```

Then you send that prompt as your next message.

Mid-session works the same way: `/delusional make this plan 10x more efficient` gives you a rewritten prompt, not a rewritten plan. Writing `/delusional` mid-sentence does nothing in Claude Code or Antigravity.

### Getting the most out of it

- **Give the starting numbers.** "p95 is 800 ms" or "the plan has 21 requirements" means less looking up and sharper targets.
- **Name what must not change,** for example "public API stays the same". That becomes the hard invariant, so the agent doesn't have to guess.
- **Edit the four points before you send the prompt.** If the target or the rule is wrong, change that line in the rewritten prompt.
- **Use it mid-session.** `/delusional` on its own rewrites the last prompt you wrote.
- **Keep the "if it falls short" part.** It asks the agent to report what it measured and what blocked it, instead of claiming success.
- **Expect research.** If the agent reads files first, it's gathering numbers for the rewrite, not doing the task.

### Openers for existing prompts

Not required, but could help! Type a short opener after `/delusional`, then paste your existing prompt underneath. The opener steers the rewrite.

```
/delusional <opener>:
<paste prompt>
```

**Pick the lever**
- `Go 100x on speed:`
- `Make it radically smaller:` (or `Delete half:`)
- `Make it total, every case:`
- `Prove it or break it:`
- `Pick the biggest lever:`, to let the skill choose

**Add a guardrail**
- `100x faster, same results:`
- `Delete half, no tests break:`
- `Every bug becomes a test, no fakes:`
- `Bigger scope, no over-engineering:`

**Give context**
- `Baseline is <number>. Aim 100x:`
- `Plan, not code. Raise the bar per phase:`
- `Keep my structure, raise the targets:`

**Build and product work**
- `Build slice, end to end, provably done:` (one thin slice that works through every layer, with a check that proves it)
- `Product feature, 10x the user outcome, no scope creep:`
- `Idea to spec, every requirement testable:` (turns a rough idea into a spec where each requirement has an acceptance check)

**Examples**
```
/delusional Delete half, no tests break:
Clean up the utils folder and remove dead code.
```
```
/delusional Plan, not code. Raise the bar per phase:
You are required to create a phased plan of the brand foundry...
```
```
/delusional Baseline is p95 800 ms. Aim 100x:
Speed up the search endpoint.
```
```
/delusional Build slice, end to end, provably done:
Add CSV export to the reports page.
```
```
/delusional Product feature, 10x the user outcome, no scope creep:
Let users save search filters.
```
```
/delusional Idea to spec, every requirement testable:
A tool that turns meeting notes into tasks in our tracker.
```

In Codex, use `$delusional` in place of `/delusional`; everything else is the same.

## Quick install (one line per tool)

Copies the latest skill from GitHub into one tool. Rerun the same line to update. It replaces that tool's pinned install, so use either this or the pinned install below.

**Claude Code**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/delusional && cp -R "$t/delusional" ~/.claude/skills/
```

**Codex**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.agents/skills && rm -rf ~/.agents/skills/delusional && cp -R "$t/delusional" ~/.agents/skills/
```

**Antigravity**
```sh
t=$(mktemp -d) && git clone -q --depth 1 https://github.com/cooperleeray/skills-for-agents.git "$t" && mkdir -p ~/.gemini/config/skills && rm -rf ~/.gemini/config/skills/delusional && cp -R "$t/delusional" ~/.gemini/config/skills/
```

Start a new agent session afterwards.

## Install (pinned to a release)

The tools load a release downloaded from GitHub, not the working copy you edit.

```sh
V=v1.0.3
B=~/.local/share/agent-skills/skills-for-agents
git clone --branch $V --depth 1 https://github.com/cooperleeray/skills-for-agents.git $B/$V
ln -sfn $V $B/current
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && ln -sfn "$B/current/delusional" "$d/delusional"
done
```

- `~/.claude/skills`: Claude Code
- `~/.agents/skills`: Codex (Antigravity also reads it)
- `~/.gemini/config/skills`: Antigravity

**Upgrade**: tag and push a new version, run the `git clone` line with the new `V`, then `ln -sfn $V $B/current`.
**Roll back**: `ln -sfn v1.0.0 ~/.local/share/agent-skills/skills-for-agents/current`.
Start a new agent session after either.

## Check the install

```sh
R=~/.local/share/agent-skills/skills-for-agents/current
T=$(git -C $R describe --tags --exact-match) || T=NONE
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  [ "$(readlink -f "$d/delusional")" = "$(readlink -f "$R/delusional")" ] && echo "PASS $d/delusional -> release $T" || echo "FAIL $d/delusional"
done
[ -z "$(git -C $R status --porcelain)" ] && echo "PASS release copy unmodified" || echo "FAIL release copy modified"
[ "$(git -C $R rev-parse HEAD)" = "$(git -C $R ls-remote origin "refs/tags/$T^{}" | cut -f1)" ] && echo "PASS matches GitHub $T" || echo "FAIL does not match GitHub"
```

All five lines should say PASS.

## More examples

**Speed (a big jump in a number)**
```
/delusional speed up the search endpoint. p95 is ~800 ms, fixtures are in fixtures/search/
```
Expect a target like "under 8 ms". The rule that can't break: identical results on every fixture. The proof: a benchmark before and after.

**Cleanup (removing a lot)**
```
/delusional clean up the utils folder
```
Expect "delete half of it, or merge into one file", with all tests still passing. The proof: lines and files deleted, plus a green test run.

**Testing (covering everything)**
```
/delusional add tests for the bugs we fixed last month
```
Expect "every bug ever fixed becomes a test that fails on the old code". The proof: a list of bugs with a matching test for each.

**Correctness (proving every rule)**
```
/delusional review the billing module for edge cases
```
Expect "find every rule the code assumes without stating, then prove each one or show a case that breaks it". The proof: one proof or one failing case for each rule.

**Plans and docs (not just code)**
```
/delusional write a phased plan for the brand foundry, with "what done looks like" for each phase
```
Expect a bigger, more specific goal, a rule like "no phase is done without a check you can run", and a proof bar for each phase.

**Codex**
```
$delusional make the onboarding flow faster
```
