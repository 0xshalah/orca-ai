---
id: TASK-001
title: Harden the Orca task graph and CLI
status: ready
owner: 
priority: P0
depends_on: []
area: cli
---

# Goal

Make the Phase 0 CLI reliable enough that a worker can use it without reading the source.

## Context

The scaffold has `orca_ai/tasks.py` and `orca_ai/cli.py`. It parses Markdown frontmatter, lists tasks, claims ownership, and validates the graph. The current implementation is the minimum; this task hardens it.

## Scope

- `orca_ai/tasks.py`
- `orca_ai/cli.py`
- `tests/test_tasks.py`
- `tests/test_cli.py`
- `docs/evidence/TASK-001/`

## Out of scope

- Worker adapters or orchestrator runtime.
- Dashboard.
- Changing task IDs or the task graph shape.

## Requirements

1. `doctor` must detect duplicate IDs, missing dependencies, cycles, invalid status, and `in_progress` without owner.
2. `claim` must refuse a task already owned by another worker; re-claiming by the same owner is idempotent.
3. `sync` must move `blocked` tasks to `ready` only when every dependency is `done`.
4. `next` must never return a task with unmet dependencies.
5. All commands must work from any current directory when invoked as `python -m orca_ai`.
6. Errors go to stderr with a non-zero exit code; successes exit 0.

## Acceptance

```bash
python -m unittest discover -s tests -v
python -m orca_ai doctor
python -m orca_ai tasks
python -m orca_ai next
```

Expected: tests pass; `doctor` exits 0; task table includes all six tasks; `next` returns `TASK-001`.

## Evidence

- `docs/evidence/TASK-001/test.log`
- `docs/evidence/TASK-001/report.md`

## Report

Use `templates/worker-report.md`. State what is proven by command output and what is still untested.
