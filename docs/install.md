# Install Notes

This repo stores portable agent skills. The canonical skill source is the `skills/` directory.

## Codex

Use the Codex-compatible manifest:

```sh
.codex-plugin/plugin.json
```

It exposes the installable skills root at `./skills/`.

## Claude Code

Copy or symlink individual skill folders from `skills/` into the Claude Code skill location you use for your machine or project.

Recommended approach:

1. Start with one skill folder.
2. Keep the folder name unchanged.
3. Keep `SKILL.md` at the root of that skill folder.
4. Re-run the target agent and invoke the skill explicitly once to confirm discovery.

## Cursor

Use the same source files as project-local agent context:

1. Copy or link the skill folder into the project where you want to use it.
2. Reference the skill name in your agent prompt or project rules.
3. Keep scripts and references next to `SKILL.md` so the workflow remains portable.

## Other Agents

For agents without a first-class skill format, copy the relevant `SKILL.md` into the agent's project instructions or reusable prompt library. Keep references and scripts with the skill when the workflow depends on them.

## Compatibility Rule

Do not put agent-specific assumptions in a skill unless the skill is explicitly for that agent. Prefer portable instructions, then add thin install adapters per agent.

