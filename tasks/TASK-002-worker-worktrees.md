---
id: TASK-002
title: Automate worker worktree and branch setup
status: blocked
owner: ""
priority: P0
depends_on: [TASK-001]
area: workers
---

# Goal

Turn `new-worker` from a command printer into a safe setup helper for isolated worker worktrees.

## Context

Workers must never share a working tree. Today `orca new-worker` prints `git worktree add` commands; the operator runs them. This task makes the workflow reproducible and hard to misuse.

## Scope

- `orca_ai/cli.py`
- `orca_ai/workspaces.py` (new)
- `tests/test_workspaces.py`
- `docs/WORKERS.md`
- `docs/evidence/TASK-002/`

## Out of scope

- Spawning workers or model adapters.
- Merging branches.
- Installing dependencies.

## Requirements

1. `orca new-worker <name> --task <ID>` validates the worker name and task ID.
2. It refuses if the branch or worktree already exists.
3. It creates the worktree at `../orca-ai-workers/<name>` from `main`.
4. It writes `docs/evidence/<ID>/worker.json` with worker, task, branch, base commit, timestamp.
5. It prints the exact next commands.
6. A `--dry-run` flag prints actions without changing the filesystem.

## Acceptance

```bash
python -m unittest discover -s tests -v
python -m orca_ai new-worker builder-1 --task TASK-001 --dry-run
git worktree list
```

Expected: dry-run makes no changes; real run creates a worktree/branch; doctor still exits 0.

## Evidence

- `docs/evidence/TASK-002/test.log`
- `docs/evidence/TASK-002/worktree.txt`
- `docs/evidence/TASK-002/report.md`

## Report

State which branches/worktrees were created and removed during verification.
