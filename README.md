# Skills

A reliable set of skills that I use as a part of my day to day.

## Install

```bash
npx skills add mnvsk97/skills
```

## Skills

| Skill | What it does |
|-------|-------------|
| [agentbreak](./skills/agentbreak/SKILL.md) | Test AI agents for resilience with fault injection, chaos proxying, and security probes |
| [eyeroll](./skills/eyeroll/SKILL.md) | Analyze videos with AI to diagnose bugs, understand tutorials, and generate structured reports |
| [skill-trust](./skills/skill-trust/SKILL.md) | Vet, lint, scan, score, find, and recommend AI agent skills |
| [test-in-isolation](./skills/test-in-isolation/SKILL.md) | Test new behavior in disposable Docker containers |
| [skillcheck](./skills/skillcheck/SKILL.md) | Review and validate agent skills before release or CI merge |
| [voice-audition](./skills/voice-audition/SKILL.md) | Find, audition, and recommend TTS voices across 9+ providers |
| [harnessctl](./skills/harnessctl/SKILL.md) | Run, compare, hand off, and fail over between coding agents |
| [agent-convo](./skills/agent-convo/SKILL.md) | Run persona-driven test conversations against AI agents |

## Layout

```
skills/
  agentbreak/SKILL.md
  eyeroll/SKILL.md
  skill-trust/SKILL.md
  test-in-isolation/SKILL.md
  skillcheck/SKILL.md
  voice-audition/SKILL.md
  harnessctl/SKILL.md
  agent-convo/SKILL.md
```

Each skill is a folder with a `SKILL.md` entry point. Skills are self-contained — clear prerequisites, workflow, and verification output.

## Validation

```bash
make validate
```

## Adding A Skill

1. Create `skills/<name>/SKILL.md` with frontmatter (`name`, `description`) and a workflow.
2. Add an entry to `registry.yaml`.
3. Run `make validate`.
