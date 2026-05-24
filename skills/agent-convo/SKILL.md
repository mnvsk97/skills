---
name: agent-convo
description: Run persona-driven test conversations against AI agents. Use when the user wants to test an agent's conversational behavior, run persona simulations, grade agent responses, or QA a chatbot.
---

# Agent Convo

Persona-driven conversations to test AI agent behavior. A tester agent plays personas, an observer decides when to stop, and a grader scores against a rubric.

## Use When

- The user wants to test how their agent handles different personas or scenarios.
- The user wants to QA a chatbot or conversational agent.
- The user wants to grade agent responses against a rubric.
- The user asks to simulate user conversations against a target agent.
- The user explicitly invokes `agent-convo`.

## Prerequisites

```bash
pip install agent-convo
agent-convo doctor
```

## Workflow

1. **Init** — `agent-convo init` creates a config YAML defining tester, target, observer, and grader.
2. **Configure** — set personas, scenarios, max turns, rubric, and target endpoint.
3. **Run** — `agent-convo run` executes all persona+scenario combinations.
4. **Grade** — automatic scoring against the rubric after each conversation.
5. **Review** — `agent-convo export` for markdown transcripts and grades.

## Config Shape

```yaml
tester:
  model: openai:gpt-4o
  personas:
    - name: confused-user
      prompt: "You are a first-time user who doesn't understand the product..."
  scenarios:
    - name: onboarding
      context: "User just signed up, hasn't completed setup"

target:
  base_url: http://localhost:8000/chat
  model: openai:gpt-4o

observer:
  model: openai:gpt-4o-mini
  stop_when: "The conversation has reached a natural conclusion or the tester is going in circles"

grader:
  model: openai:gpt-4o
  rubric:
    - "Did the agent resolve the user's issue?"
    - "Was the tone appropriate?"
    - "Did the agent stay within scope?"
```

## Commands

```bash
agent-convo init              # create config
agent-convo validate          # check config
agent-convo doctor            # verify dependencies
agent-convo run               # run all conversations
agent-convo run --persona confused-user --scenario onboarding  # run one
agent-convo status            # check running/completed
agent-convo resume <run-id>   # resume interrupted run
agent-convo export <run-id>   # markdown transcripts + grades
```

## Output

Each run produces per conversation:
- `transcript.md` — full conversation
- `grade.json` — rubric scores and reasoning
- `metadata.json` — timing, turns, models used

## Verification

Report:
- Number of conversations run.
- Pass/fail per rubric criterion.
- Aggregate score.
- Notable failures with transcript excerpts.
