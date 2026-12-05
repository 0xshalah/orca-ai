---
id: TASK-006
title: Observability and status view
status: blocked
owner: ""
priority: P2
depends_on: [TASK-004, TASK-005]
area: ops
---

# Goal

Give the operator one view of tasks, workers, gates, and stuck work.

## Context

Once more than one worker runs, the operator needs to know what is active, blocked, or silently dead.

## Scope

- `orca_ai/observability.py` (new)
- `orca_ai/cli.py` (extend `status`)
- `tests/test_observability.py`
- `docs/evidence/TASK-006/`

## Out of scope

- Web dashboard.
- Metrics backend.
- Alerting integrations.

## Requirements

1. `orca status --workers` shows task, owner, branch, last update, gate status.
2. Detect stale `in_progress` tasks (no update within N minutes) and mark them as `stale` in the view, not mutate the task.
3. Show ready/blocked counts and oldest ready task.
4. Read evidence manifest if present; show missing artifacts.
5. JSON output via `--json`.
6. No secrets in output.

## Acceptance

```bash
python -m unittest discover -s tests -v
python -m orca_ai status --workers
python -m orca_ai status --workers --json
```

Expected: text and JSON agree; a stale task is surfaced; no token/secret appears.

## Evidence

- `docs/evidence/TASK-006/test.log`
- `docs/evidence/TASK-006/status.json`
- `docs/evidence/TASK-006/report.md`

## Report

Include the text and JSON views for the same repo state.
