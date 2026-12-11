# skills-for-agents

Agent skills that work in Claude Code, Codex and Antigravity. Each skill is a folder with a `SKILL.md`.

| Skill | What it does |
|---|---|
| [`delusional`](delusional/SKILL.md) | Rewrites a prompt to aim 10x–100x higher, with a hard invariant and a proof bar. Run it yourself with `/delusional`; it never runs on its own. |

## Install

Copy a skill folder into each tool's global skills folder:

```sh
for d in ~/.claude/skills ~/.agents/skills ~/.gemini/config/skills; do
  mkdir -p "$d" && cp -R delusional "$d/"
done
```

- `~/.claude/skills`: Claude Code CLI and the Claude desktop app
- `~/.agents/skills`: Codex CLI and the Codex desktop app
- `~/.gemini/config/skills`: Antigravity CLI and the Antigravity desktop app
