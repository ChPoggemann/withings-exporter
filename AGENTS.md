# Repository Instructions

## Purpose

Withings Exporter retrieves personal health records through OAuth, stores them
in SQLite and exports JSON and CSV. Treat the repository as public. Never
publish credentials, authorization URLs, health records, exports or raw logs.
Keep the user's ~/.withings directory outside the checkout. Use synthetic
fixtures and temporary homes. Setup, live sync, scheduler changes and manual
API probes require explicit authorization.

## Structure

- `src/withings_exporter/` contains the CLI, API client, storage and scheduler.
- `tests/unit/` contains offline tests. Put live tests under `tests/integration/`.
- `scripts/debug_*.py` contains manual diagnostics for authorized use only.

## Environment and Dependencies

- Use uv for Python environments and dependency management.
- Use the Python version declared in `.python-version`.
- Declare dependencies only in `pyproject.toml`.
- Keep Ruff, ty, and pytest in the `dev` dependency group.
- Commit `uv.lock` with dependency changes. Keep the three-day minimum age
  for new package resolutions in `tool.uv.exclude-newer`.
- Create a separate environment per checkout. Never copy a virtual environment,
  local credentials, runtime data, or caches between development hosts.
- Keep CI actions pinned to full commit SHAs and permissions read-only.
- When changing uv, update the version pin and matching Linux archive checksum
  together. Keep deployments separate from quality checks.
- Run tools through `uv run --locked`.
- Do not use global tool installations as project dependencies.
- Do not change dependencies or Python versions incidentally.
- Review lockfile changes and explain intentional updates.

## Setup

    uv sync --locked --group dev

## Required Checks

    uv run --locked --group dev ruff check .
    uv run --locked --group dev ruff format --check .
    uv run --locked --group dev ty check
    uv run --locked --group dev pytest

## Formatting

    uv run --locked ruff check --fix .
    uv run --locked ruff format .

Review automatic fixes before committing.

## Code

- Use English for identifiers, comments, and technical documentation.
- Add type annotations to new or changed function signatures.
- Keep modules focused and side effects explicit.
- Separate business logic from external services and hardware.
- Handle failures at application boundaries with useful context.
- Keep configuration outside business logic.

## Tests

- Test behavior and meaningful failure cases.
- Keep default tests independent of network services and hardware.
- Mock external boundaries in unit tests.
- Mark every test requiring real services or hardware as `integration`.
- Use temporary directories for test output.
- Use synthetic or sanitized fixtures.
- Do not execute live integration tests unless authorized.

## Scope and Operations

- Keep changes within the requested task.
- Treat deployment and infrastructure changes as separate work.
- Do not alter host settings or remote services without authorization.
- Never commit secrets, private data, or generated runtime output.

## Completion

- Run all required checks after relevant code changes.
- Update documentation when behavior or operation changes.
- Report checks that could not run and explain why.
- Do not claim successful validation without execution evidence.
