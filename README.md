# skills-for-agents

Agent skills that work in Claude Code, Codex and Antigravity. Each skill is a folder with a `SKILL.md`.

| Skill | What it does | Run it |
|---|---|---|
| [`delusional`](delusional/SKILL.md) | Rewrites a prompt to aim 10x–100x higher, with a hard invariant and a proof bar. Returns the new prompt without running it. | `/delusional <prompt>` (Claude Code, Antigravity), `$delusional <prompt>` (Codex) |

Skills here are manual only. None of the agents will start them on their own:

- Claude Code and Antigravity: `disable-model-invocation: true` in `SKILL.md`
- Codex: `policy.allow_implicit_invocation: false` in `agents/openai.yaml`

## Install

Clone once, then symlink each skill folder into every tool's global skills folder. The tools load the skill from this clone, so `git pull` updates every agent at once.

```sh
git clone https://github.com/cooperleeray/skills-for-agents.git ~/repos/cooperleeray/skills-for-agents
R=~/repos/cooperleeray/skills-for-agents
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && ln -sfn "$R/delusional" "$d/delusional"
done
```

| Folder | Read by |
|---|---|
| `~/.claude/skills` | Claude Code CLI and the Claude desktop app |
| `~/.agents/skills` | Codex CLI and the Codex desktop app (Antigravity also reads it) |
| `~/.gemini/config/skills` | Antigravity CLI and the Antigravity desktop app |

## Update

```sh
git -C ~/repos/cooperleeray/skills-for-agents pull --ff-only
```

Start a new agent session afterwards: skills are read when a session starts.

## Check the install

```sh
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  printf '%-28s -> %s\n' "$d/delusional" "$(readlink "$d/delusional" || echo 'NOT A SYMLINK')"
done
git -C ~/repos/cooperleeray/skills-for-agents log -1 --oneline
```

Each line should point at `~/repos/cooperleeray/skills-for-agents/delusional`.
