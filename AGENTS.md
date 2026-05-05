# Skills Repository Guidance

This repository is Saikrishna's personal collection of agent skills: workflows created here, useful skills adapted over time, and project-linked skills used day to day. These skills should stay portable across Codex, Claude Code, Cursor, and other coding agents where practical.

## Repository Rules

- Keep installable skills under `skills/engineering/`, `skills/productivity/`, or `skills/misc/`.
- Keep unfinished or setup-specific skills under `.out-of-scope/personal/`.
- Keep retired skills under `.out-of-scope/deprecated/`.
- Keep each skill in its own folder with a required `SKILL.md`.
- Use lowercase kebab-case folder names, matching the `name` field in `SKILL.md`.
- Keep `registry.yaml` in sync with every real skill folder.
- Keep `.codex-plugin/plugin.json` in sync with every active installable skill.
- Keep skill instructions concise. Put detailed references in `references/`, repeatable code in `scripts/`, and reusable output files in `assets/`.
- Do not add README-style documentation inside individual skill folders. Use the top-level `README.md`, bucket `README.md` files, and `registry.yaml` for catalog context.
- Treat `draft` skills as idea capture until the trigger conditions, workflow, and validation path are specific enough to use.
- When a skill is intended for a specific project, record that in `registry.yaml` instead of baking local project paths into the skill.
- Run `make validate` after adding or changing skills.

## Skill Lifecycle

1. Capture the idea in `registry.yaml`.
2. Create or update the skill folder from `templates/skill/`.
3. Tighten `SKILL.md` until it has clear trigger conditions and a short operating workflow.
4. Add scripts, references, or assets only when they remove real repeated work.
5. Validate the skill on at least one realistic prompt before marking it `active`.

## Active Skill Standard

An `active` skill must have:

- A concrete `description` that includes natural trigger language.
- A short workflow that tells an agent what to do first, what to avoid, and how to verify.
- A matching entry in `registry.yaml`.
- A path under `skills/`.
- An entry in `.codex-plugin/plugin.json`.
- Optional `agents/openai.yaml` only when the skill is ready to show in UI lists.
