---
name: test-in-isolation
description: Use this skill when the user wants to test new behavior, code, packages, scripts, CLIs, or user workflows in an isolated Docker container, run tests in a disposable clean environment, reproduce failures away from the host machine, test safely, or explicitly invokes test-in-isolation.
---

# Test In Isolation

## Use When

- The user asks to test new behavior in isolation, in a container, or in a clean environment.
- The user wants to verify a package, script, CLI, install flow, or project test suite without relying on host-installed dependencies.
- The user wants to reproduce a failure away from the host machine.
- The user asks to run unfamiliar or potentially messy code safely.
- The user explicitly invokes `test-in-isolation`.

## Do Not Use When

- The project already has a required remote CI-only workflow and the user asks to use that instead.
- The task is only static code review and no test execution is requested.
- The requested behavior requires private host state, GUI interaction, hardware access, or credentials that should not be copied into a container.

## Workflow

1. Inspect the project for existing test infrastructure: `Dockerfile`, `docker-compose.yml`, `.devcontainer/`, package manager files, and documented test commands.
2. Identify what behavior needs proof: install, import, command output, unit test, integration test, migration, or user workflow.
3. Prefer existing Docker or Compose definitions. If none exist, create the smallest `docker run --rm` command needed.
4. Mount the workspace read-only unless the test must write build artifacts, caches, or reports.
5. Keep host secrets out of the container unless the test explicitly requires them and the user has approved.
6. Run the narrowest meaningful proof first, then broaden if needed.
7. Capture the exact command, result, and cleanup status.

## Patterns

### Python

```sh
docker run --rm -v "$PWD":/workspace:ro -w /workspace python:3.12-slim \
  sh -c 'pip install -e . && pytest'
```

### Python with uv

```sh
docker run --rm -v "$PWD":/workspace:ro -w /workspace ghcr.io/astral-sh/uv:python3.12-bookworm \
  sh -c 'uv sync --frozen && uv run pytest'
```

### Node (npm)

```sh
docker run --rm -v "$PWD":/workspace:ro -w /workspace node:22-slim \
  sh -c 'npm ci && npm test'
```

### Node (pnpm)

```sh
docker run --rm -v "$PWD":/workspace:ro -w /workspace node:22-slim \
  sh -c 'corepack enable && pnpm install --frozen-lockfile && pnpm test'
```

### Go

```sh
docker run --rm -v "$PWD":/workspace:ro -w /workspace golang:1.22-alpine \
  sh -c 'go test ./...'
```

### Docker Compose

```sh
docker compose run --rm test
docker compose down --volumes --remove-orphans
```

## Command Selection

- Node projects: infer the package manager from lockfiles, install with the matching frozen/clean install command, then run the project test script.
- Python projects: prefer project metadata (`pyproject.toml`, `requirements*.txt`, `uv.lock`, `poetry.lock`); run the declared test command.
- Multi-service projects: prefer Compose when service dependencies are required.
- Unknown projects: ask for the intended test command only after inspecting the repository.
- One-off behavior checks: use the smallest image and a direct command.

## Verification Output

Report:

- Whether Docker was available.
- The behavior tested and the container strategy used.
- The exact command run.
- Pass/fail result and the most relevant failure lines.
- Any cleanup performed.
