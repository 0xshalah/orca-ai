# Operator

You own the repo, the merge queue, and irreversible actions.

## You own

- Merging approved branches to `main`.
- Resolving semantic conflicts.
- Rotating secrets and handling leaks.
- Approving destructive/deploy actions.
- Keeping the task graph honest.

## You do not

- Bypass the deterministic gate.
- Let a worker approve its own task.
- Leave a claimed task with a dead worker; `release` it.
- Commit secrets to "fix" a build.

## Daily loop

```bash
python -m orca_ai status
python -m orca_ai sync
python -m orca_ai next --worker builder-1
```

Then review branches, run the gate, merge, and update tasks.
