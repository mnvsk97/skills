# Saikrishna's Agent Skills

Small, composable agent skills for the engineering loops I use repeatedly: testing, debugging, project hygiene, writing, and agent workflows.

The point of this repo is to keep my day-to-day agent workflows sharp, reusable, and easy to link into real projects. A skill should make a useful habit repeatable without turning the agent into a heavyweight process owner.

## Layout

- `skills/engineering/` - daily code work.
- `skills/productivity/` - non-code workflow tools.
- `skills/misc/` - useful but infrequent tools.
- `.out-of-scope/personal/` - draft or setup-specific skills that are not published in the plugin manifest.
- `.out-of-scope/deprecated/` - retired skills.
- `.codex-plugin/plugin.json` - Codex-compatible install manifest.
- `registry.yaml` - catalog of skills, status, ownership notes, and project links.
- `templates/skill/` - starter templates for new skills.
- `scripts/validate_skills.py` - repository consistency checks.

## Why This Exists

Agents are useful when they have tight feedback loops and clear operating habits. This repo collects my own habits as small skills that can be installed, edited, and linked into real projects.

The first active skills focus on reliable feedback loops: isolated container testing and skill validation.

## Quickstart

From this repository:

```sh
make validate
```

CI runs the same checks through:

```sh
make skillcheck
```

Install or link the skills using whichever agent supports your target format. For Codex, use the plugin manifest at `.codex-plugin/plugin.json`.

See [docs/install.md](./docs/install.md) for Codex, Claude Code, Cursor, and generic agent notes.

## Reference

### Engineering

- [docker-isolated-testing](./skills/engineering/docker-isolated-testing/SKILL.md) - Build and run project tests inside disposable Docker containers for isolation and reproducibility.
- [skillcheck](./skills/engineering/skillcheck/SKILL.md) - Review and validate agent skills before release or CI merge.

### Personal Drafts

These are idea capture folders. They are intentionally excluded from `.codex-plugin/plugin.json` until their workflows are ready.

| Skill | Status | Purpose |
| --- | --- | --- |
| `eyeroll` | draft | Placeholder for the future workflow. |
| `box` | draft | Placeholder for the future workflow. |
| `voice-suggester` | draft | Placeholder for voice, tone, or wording suggestion workflows. |
| `agentbreak` | draft | Placeholder for the future workflow. |

## Adding A Skill

1. Copy `templates/skill/SKILL.md.template` into the right bucket as `SKILL.md`.
2. Fill in `name`, `description`, trigger conditions, workflow, and verification.
3. Add an entry to `registry.yaml`.
4. If the skill is active and installable, keep it under `skills/`.
5. Keep the body short; move detailed material into `references/` only when needed.
6. Run `make validate`.

## Validation

Run:

```sh
make validate
```

GitHub Actions runs `make skillcheck` on pushes and pull requests.
