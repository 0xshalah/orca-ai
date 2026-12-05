# Task graph

Each `tasks/TASK-*.md` file is one unit of work. The frontmatter is the machine-readable state; the body is the human/agent brief.

## Frontmatter

```yaml
---
id: TASK-001
title: Short imperative
status: blocked | ready | in_progress | review | done
owner: ""
priority: P0 | P1 | P2
depends_on: [TASK-000]
area: cli | workers | gate | artifacts | orchestrator | ops
---
```

## Rules

- IDs are unique and monotonic.
- `depends_on` must reference existing tasks.
- A task is `ready` only when every dependency is `done`.
- A task has at most one owner.
- `review` means "ready for review", not approved.
- `done` requires acceptance + evidence + reviewer approval.
- If a task needs a file owned by another task, split the task or serialize.

## Commands

```bash
python -m orca_ai tasks
python -m orca_ai status
python -m orca_ai next
python -m orca_ai brief TASK-001
python -m orca_ai claim TASK-001 --worker builder-1
python -m orca_ai sync
python -m orca_ai review TASK-001
python -m orca_ai approve TASK-001
```

## Adding a task

1. Copy an existing task.
2. Assign the next ID.
3. Set `status: blocked` unless it has no dependencies.
4. Write goal, context, scope, out-of-scope, acceptance, evidence.
5. Run `python -m orca_ai doctor`.
