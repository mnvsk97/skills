---
name: docker-isolated-testing
description: Use this skill when the user wants to test in Docker containers, test in isolation, run tests in a disposable container, reproduce failures away from the host machine, or explicitly invokes docker-isolated-testing.
---

# Docker Isolated Testing

## Use When

- The user asks to test in Docker containers, test in isolation, or run a disposable test environment.
- The user wants reproducible verification without relying on host-installed dependencies.
- The user explicitly invokes `docker-isolated-testing`.

## Do Not Use When

- The project already has a required remote CI-only workflow and the user asks to use that instead.
- The task is only static code review and no test execution is requested.

## Workflow

1. Inspect the project for an existing `Dockerfile`, `docker-compose.yml`, `.devcontainer/`, package manager files, and documented test commands.
2. Prefer existing Docker or Compose definitions. If none exist, create the smallest temporary container plan needed to install dependencies and run tests.
3. Mount the workspace read-only unless the test command must write build artifacts, caches, or snapshots. Put writable caches in named Docker volumes or temporary directories.
4. Keep host secrets out of the container unless the test explicitly requires them and the user has approved that scope.
5. Run the narrowest meaningful test first, then broaden if it passes or if the failure suggests a wider integration issue.
6. Capture the exact image, command, working directory, mounted paths, environment variables, and test result.
7. Clean up disposable containers after the run. Preserve logs and generated artifacts only when they help debug a failure.

## Command Selection

- Node projects: infer the package manager from lockfiles, install with the matching frozen/clean install command, then run the project test script.
- Python projects: prefer project metadata such as `pyproject.toml`, `requirements*.txt`, `uv.lock`, or `poetry.lock`; run the declared test command when available.
- Multi-service projects: prefer Compose when service dependencies are required.
- Unknown projects: ask for the intended test command only after inspecting the repository.

## Verification Output

Report:

- Whether Docker was available.
- The container strategy used.
- The exact test command run.
- Pass/fail result and the most relevant failure lines.
- Any cleanup performed.

