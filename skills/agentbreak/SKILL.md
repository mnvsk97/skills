---
name: agentbreak
description: Test AI agents for resilience using AgentBreak. Use when the user asks to chaos test an agent, find failure modes, red-team MCP tools, test fault tolerance, or assess agent reliability and recovery behavior.
---

# AgentBreak

Test AI agents for resilience through fault injection, chaos proxying, and security probes.

## Use When

- The user asks to test their agent for resilience, reliability, or fault tolerance.
- The user wants to chaos test, stress test, or red-team an LLM app.
- The user asks to test MCP tools for poisoning, rug pulls, or transport failures.
- The user wants to verify retry logic, error handling, or graceful degradation.
- The user explicitly invokes `agentbreak`.

## Prerequisites

```bash
pip install agentbreak
agentbreak --help
```

## Workflow

1. **Check AgentBreak** — verify the CLI is installed, install if missing.
2. **Map the system** — inspect the repo for provider, framework, MCP usage, retry logic, error handling, and guardrails.
3. **Initialize** — run `agentbreak init` to create `.agentbreak/application.yaml` and `scenarios.yaml`.
4. **Configure mode**:
   - **Mock mode** for demos, CI, and smoke tests (no API keys needed).
   - **Proxy mode** for real agent resilience testing (route traffic through AgentBreak).
5. **Validate** — `agentbreak validate` (add `--test-connection` for proxy mode).
6. **Serve** — `agentbreak serve -v`, wait for `/healthz`.
7. **Exercise the agent** — in proxy mode, run the actual agent through AgentBreak. In mock mode, send direct requests.
8. **Read scorecard** — `curl localhost:5005/_agentbreak/scorecard`.
9. **Report** — coverage per lane, score, observed failures, and suggested fixes.

## Four Test Lanes

| Lane | What it covers |
|------|---------------|
| LLM failures | Outages, brownouts, rate limits, malformed outputs, streaming failures |
| Skill supply chain | Malicious skills, unsafe downloads, secret access, exfiltration |
| Guardrails | Input/output validation, tool-argument checks, PII/secrets redaction |
| MCP server/tools | Transport failures, bad schemas, poisoning, rug pulls, cross-tool attacks |

## Quick Start (Mock Mode — CI-safe)

```bash
agentbreak init
agentbreak serve &
sleep 2

# Point your agent at the proxy
export OPENAI_BASE_URL=http://localhost:5005/v1
# or
export ANTHROPIC_BASE_URL=http://localhost:5005

# Run your agent, then check score
curl -s http://localhost:5005/_agentbreak/scorecard
```

## Quick Start (Proxy Mode — Real Testing)

```bash
agentbreak init
# Edit .agentbreak/application.yaml: mode: proxy
agentbreak validate --test-connection
agentbreak serve -v &

# Run your agent normally — traffic flows through AgentBreak
# Check scorecard after
curl -s http://localhost:5005/_agentbreak/scorecard
```

## MCP Testing

```bash
agentbreak inspect    # discover tools from your MCP server
agentbreak serve      # proxy both LLM and MCP traffic
```

## Verification

Report:
- Each lane as `tested`, `partial`, `not present`, or `blocked`.
- Traffic summary and scenario coverage.
- Score and observed failures with evidence.
- Suggested code fixes.
