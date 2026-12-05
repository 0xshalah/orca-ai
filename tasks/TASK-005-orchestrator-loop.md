---
id: TASK-005
title: Orchestrator loop with one worker adapter
status: blocked
owner: ""
priority: P1
depends_on: [TASK-002, TASK-003]
area: orchestrator
---

# Goal

Run one real worker through the full task lifecycle from a single command.

## Context

The CLI can claim tasks and print worktree commands, but a human still drives every step. This task adds the smallest useful orchestrator: one adapter, one task at a time.

## Scope

- `orca_ai/orchestrator.py` (new)
- `orca_ai/adapters/base.py` (new)
- `orca_ai/adapters/hermes.py` (new, first adapter)
- `orca_ai/cli.py` (add `run` command)
- `tests/test_orchestrator.py`
- `docs/evidence/TASK-005/`

## Out of scope

- Multiple adapters.
- Scheduler/quotas.
- Automatic merge.
- Dashboard.

## Requirements

1. `orca run --adapter hermes --max-tasks 1` selects a ready task, claims it, creates a worktree, and spawns the adapter.
2. Adapter interface: `spawn(task, worktree)`, `poll()`, `collect()`, `kill()`.
3. Timeout is configurable; a timed-out worker returns the task to `ready` and records why.
4. On exit 0, run the gate; if gate passes, mark `review`; otherwise `in_progress` with the failing output.
5. The orchestrator never merges to `main`.
6. Logs go to `docs/evidence/<ID>/orchestrator.log`.

## Acceptance

```bash
python -m unittest discover -s tests -v
python -m orca_ai run --adapter hermes --max-tasks 1 --dry-run
```

Expected: dry-run prints the selected task and commands; a fake adapter test exercises success, timeout, and gate failure.

## Evidence

- `docs/evidence/TASK-005/test.log`
- `docs/evidence/TASK-005/orchestrator.log`
- `docs/evidence/TASK-005/report.md`

## Report

State which adapter was exercised and what was real vs mocked.
