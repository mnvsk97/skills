---
name: skill-trust
description: Vet, lint, scan, score, find, and recommend AI agent skills using the skill-trust CLI. Use when the user wants to decide whether a skill is safe, check skill quality, find skills, or run behavior tests against skills.
---

# Skill Trust

Trust checks and recommendations for AI agent skills.

## Use When

- The user wants to vet, trust, or review a skill before installing.
- The user asks to lint a SKILL.md file for quality or security issues.
- The user wants to find or recommend skills from skills.sh.
- The user asks to run behavior tests against a skill.
- The user asks to record or assert skill traces.
- The user explicitly invokes `skill-trust`.

## Prerequisites

```bash
npx @mnvsk97/skill-trust@latest --help
```

No global install required — `npx` runs it directly.

## Commands

### Lint (fast, offline)

```bash
npx @mnvsk97/skill-trust@latest lint ./my-skill
```

Checks frontmatter, description quality, file references, script permissions, and security patterns. Exit 0 = pass, exit 1 = errors found.

### Vet (trust verdict)

```bash
npx @mnvsk97/skill-trust@latest vet ./my-skill
npx @mnvsk97/skill-trust@latest vet owner/repo@skill-name
```

Verdicts: `recommended`, `review`, or `blocked`.

### Scan (LLM semantic security review)

```bash
export LLM_API_KEY=... LLM_API_URL=https://api.openai.com/v1 LLM_MODEL=...
npx @mnvsk97/skill-trust@latest scan ./my-skill
```

### Find and Recommend

```bash
npx @mnvsk97/skill-trust@latest find "React performance"
npx @mnvsk97/skill-trust@latest recommend "React performance" --vet
```

### Behavior Testing

```bash
npx @mnvsk97/skill-trust@latest init --skill my-skill   # generate skill-test.yaml
npx @mnvsk97/skill-trust@latest test                     # run in Docker
npx @mnvsk97/skill-trust@latest record ./suite.yaml      # capture traces
npx @mnvsk97/skill-trust@latest assert ./suite.yaml      # validate traces
```

Behavior tests require Docker and Claude auth (`ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN`).

## Workflow

1. **Lint first** — fast, no API keys: `npx @mnvsk97/skill-trust@latest lint <path>`.
2. **Vet for trust** — when the user is deciding whether to install.
3. **Scan for depth** — when static checks aren't enough and an LLM review is warranted.
4. **Test for behavior** — when the user wants proof the skill activates and behaves correctly.

## Verification

Report:
- Verdict (recommended / review / blocked) with short reasons.
- Lint errors and warnings.
- Trust signals (tool risk, provenance, install count).
- Behavior test pass/fail with assertion details.
