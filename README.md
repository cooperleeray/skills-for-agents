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

## Install (pinned to a release)

The tools load a release downloaded from GitHub, not the working copy you edit.

```sh
V=v1.0.1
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
