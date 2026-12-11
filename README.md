# skills-for-agents

Agent skills that work in Claude Code, Codex and Antigravity. Each skill is a folder with a `SKILL.md`.

| Skill | What it does |
|---|---|
| [`delusional`](delusional/SKILL.md) | Rewrites a prompt to aim 10x–100x higher, with a hard invariant and a proof bar. Run it with `/delusional` (Claude Code) or `$delusional` (Codex). Claude Code never runs it on its own; other tools may ignore `disable-model-invocation`. |

## Install

From the repo root, copy a skill folder into each tool's global skills folder:

```sh
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && cp -R delusional "$d/"
done
```

- `~/.claude/skills`: Claude Code CLI and the Claude desktop app
- `~/.agents/skills`: Codex CLI and the Codex desktop app
- `~/.gemini/config/skills`: Antigravity CLI and the Antigravity desktop app

Antigravity also reads `~/.agents/skills`; its `~/.gemini` copy wins on a name clash, so update all three copies together.
