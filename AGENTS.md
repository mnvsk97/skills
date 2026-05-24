# Skills Repository Guidance

This repository is Saikrishna's personal collection of agent skills — the distribution layer for skills that live in their source project repos. Skills here are portable across Claude Code, Codex, Cursor, and other coding agents.

## Repository Rules

- Keep all skills under `skills/<name>/SKILL.md`.
- Use lowercase kebab-case folder names matching the `name` field in SKILL.md frontmatter.
- Keep `registry.yaml` in sync with every skill folder.
- Keep skill instructions self-contained: clear prerequisites, workflow, and verification.
- Put detailed references in `references/` within the skill folder only when needed.
- Run `make validate` after adding or changing skills.

## Skill Standard

Every skill must have:

- A concrete `description` in frontmatter with natural trigger language.
- A "Use When" section listing activation signals.
- A "Prerequisites" section with install commands.
- A "Workflow" section telling the agent what to do.
- A "Verification" section describing expected output.
- A matching entry in `registry.yaml`.

## Adding A Skill

1. Create `skills/<name>/SKILL.md`.
2. Add an entry to `registry.yaml`.
3. Run `make validate`.
