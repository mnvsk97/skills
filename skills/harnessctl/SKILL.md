---
name: harnessctl
description: Run, compare, hand off, and fail over between coding agents (Claude Code, Codex, Gemini, Cursor, DeepAgents, OpenCode). Use when the user wants to switch agents, compare outputs, set up failover, or run agent pipelines.
---

# Harnessctl

One CLI for all your coding agents. Run, compare, hand off, and fail over between them.

## Use When

- The user wants to run a task with a specific coding agent.
- The user wants to compare how different agents handle the same prompt.
- The user wants to hand off context from one agent to another.
- The user wants to set up automatic failover between agents.
- The user wants to run a multi-stage pipeline across agents.
- The user explicitly invokes `harnessctl`.

## Prerequisites

```bash
npm install -g harnessctl
harnessctl setup
harnessctl doctor    # verify configured agents
```

Or via Homebrew: `brew install mnvsk97/tap/harnessctl`.

## Commands

### Run

```bash
harnessctl run "fix the auth bug"
harnessctl run --agent codex "refactor the database layer"
harnessctl run --agent claude "review and add tests"
```

### Compare

```bash
harnessctl compare "fix this bug" --agents codex,claude
harnessctl compare "fix this bug" --agents codex,claude --judge claude
```

### Hand Off

```bash
harnessctl run --agent codex "refactor auth"
# run: 1713364500000-codex
harnessctl handoff 1713364500000-codex --agent claude "review and add tests"
```

### Pipeline

```bash
harnessctl pipeline "build auth module" --plan codex --build claude --test codex
```

### Failover

Configure in `~/.harnessctl/agents/claude.yaml`:
```yaml
fallback: codex
auto_failover: true
failover_transfer: transcript
```

### Other

```bash
harnessctl list                  # configured agents
harnessctl doctor                # health checks
harnessctl logs                  # run history
harnessctl stats --cost          # spend summary
harnessctl shell --agent claude  # interactive shell
harnessctl run --resume          # resume latest session
```

## Supported Agents

| Agent | Resume | Handoff | Failover |
|-------|--------|---------|----------|
| Claude Code | yes | full | full |
| Codex | no | full | full |
| DeepAgents | yes | summary | summary |
| Gemini | yes | full | summary |
| Cursor | yes | full | summary |
| OpenCode | no | no | summary |

## Verification

Report:
- Which agent was used and why.
- Run ID for future handoff/resume.
- Result summary (pass/fail, changes made).
- Cost if `--budget` was set.
