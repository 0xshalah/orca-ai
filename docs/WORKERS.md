# Workers — Roles and Contracts

## 1. Roles

| Role | Owns | Does not |
|---|---|---|
| Planner | Task graph, priorities, dependencies, scope boundaries. | Implement code. |
| Researcher | Verified facts, API shapes, prior art, constraints. | Write production code. |
| Builder | One task in one worktree. | Review/approve own work; merge main. |
| Reviewer | Diff review, acceptance rerun, regression check. | Rewrite the task silently. |
| Operator | Merge, deploy, secrets, conflict resolution. | Bypass the gate. |

A worker can hold multiple roles across tasks, but never reviewer + builder on the same task.

## 2. Worker contract

Every worker must:

1. Run `python -m orca_ai context`.
2. Read `docs/ARCHITECTURE.md` and `docs/WORKERS.md`.
3. Pick one task via `python -m orca_ai next` or receive a task ID from the operator.
4. Claim it: `python -m orca_ai claim <TASK-ID> --worker <name>`.
5. Create a worktree: `python -m orca_ai new-worker <name> --task <TASK-ID>`.
6. Read the full task file: `python -m orca_ai brief <TASK-ID>`.
7. Implement only the task scope.
8. Run acceptance commands and save evidence.
9. Commit with `type(TASK-ID): summary`.
10. Mark `review` and report; do not approve own work.

## 3. Branch and worktree rules

- Branch: `worker/<worker>/<TASK-ID>`.
- Worktree: `../orca-ai-workers/<worker>`.
- Base: current `main`.
- Rebase before review: `git fetch origin && git rebase origin/main`.
- One task per branch; do not reuse a branch for a second task.
- Delete the worktree after merge.

## 4. File ownership

Each task declares:

- `scope`: files/directories the worker may edit.
- `out_of_scope`: files it must not edit.

If a change needs a file outside scope:

1. Stop.
2. Write the reason in the task report.
3. Ask the operator to expand the scope or create a new task.

Shared files (`README.md`, `pyproject.toml`, `AGENTS.md`, `docs/CONTEXT.md`) are **operator-owned** unless the task explicitly includes them.

## 5. Verification

A worker report is not evidence. Evidence is:

- The acceptance command and its output.
- A test count before/after.
- A smoke result (HTTP status, CLI output, screenshot).
- A path under `docs/evidence/<TASK-ID>/`.

If the acceptance command cannot run, mark the task `blocked`, not `done`.

## 6. Report format

Use `templates/worker-report.md`:

```markdown
# Worker report — TASK-001
- Worker:
- Branch:
- Base commit:
- Status: review | blocked

## What changed
- File: symbol/behavior

## Acceptance
- Command:
- Result:
- Evidence:

## Risks / limitations
- ...

## Follow-up tasks
- ...
```

## 7. Conflict rules

- Two tasks touching the same file should be serialized.
- If a merge conflict appears, the second worker rebases and resolves only within its scope.
- Never resolve a conflict by deleting the other worker's change.
- If the conflict is semantic, stop and ask the operator.

## 8. Model and tooling

- Workers may use any CLI agent (Hermes, Codex, Claude Code, opencode).
- The repo instructions are model-agnostic; do not depend on one vendor's UI.
- Model credentials live outside the repo.
- Do not paste prompts, tokens, or customer data into task files.

## 9. Definition of done (worker view)

- Acceptance command passes.
- Evidence saved.
- Report written.
- Task status `review`.
- Branch pushed (never to `main`).
- Reviewer can reproduce the result from the report alone.
