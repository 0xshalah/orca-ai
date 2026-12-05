# AGENTS.md — Worker Instructions

You are a worker in the **Orca AI** repository. The repo is the shared source of truth. Your job is to execute exactly one task at a time, in an isolated branch, with evidence.

## Read order (do not skip)

1. `python -m orca_ai context` — prints `docs/CONTEXT.md` + `docs/GOALS.md`.
2. `docs/ARCHITECTURE.md`
3. `docs/WORKERS.md`
4. Your task file in `tasks/`.

If any of these files is missing or contradictory, stop and report to the operator. Do not invent missing context.

## Hard rules

- **One task per worker.** Never work on two task IDs in one branch.
- **Never push to `main`.** Use branch `worker/<worker-name>/<TASK-ID>`.
- **Never edit files outside your task's scope.** If you need another file, update the task or ask the operator.
- **Never add a dependency** unless the task explicitly allows it.
- **Never commit secrets**, tokens, cookies, `.env`, customer data, or private keys.
- **Never merge or approve your own work.** A different worker or the operator reviews.
- **Never claim "done" without running the acceptance commands** and saving evidence.

## Task lifecycle

```bash
python -m orca_ai next
python -m orca_ai claim TASK-001 --worker builder-1
python -m orca_ai new-worker builder-1 --task TASK-001
# create the worktree command printed by the CLI
python -m orca_ai brief TASK-001
```

Then implement, test, commit, and report.

When finished:

```bash
python -m orca_ai review TASK-001
```

`review` means "ready for human/reviewer inspection", not "approved". Only the operator or a different reviewer runs `approve`.

## Branch and worktree

- Branch: `worker/<worker-name>/<TASK-ID>`.
- Worktree path: `../orca-ai-workers/<worker-name>`.
- Rebase on `main` before requesting review; never force-push `main`.
- One commit per logical change, with the task ID in the message:

  ```
  feat(TASK-001): add orca next command
  ```

## Scope discipline

The task file lists `scope` and `out_of_scope`. Treat them as hard boundaries. If a change requires touching a shared file, make the smallest edit and call it out in the report. If two tasks need the same file, stop and ask the operator to split the task.

## Verification contract

Every task must provide:

- The exact acceptance command(s) from the task file.
- The command output (exit code, test count, smoke result).
- Evidence paths under `docs/evidence/` if the task produces artifacts.
- A short report using `templates/worker-report.md`.

A passing unit test is not proof of a working flow. Exercise the real CLI/HTTP path the task describes.

## Report template

Use `templates/worker-report.md`. Include:

- Task ID and branch.
- What changed (files/symbols).
- Acceptance commands and results.
- Evidence paths.
- Known limitations, risks, or follow-up tasks.
- What is still a claim rather than a proof.

## Communication

- Do not contact judges, external users, or vendors on behalf of the repo.
- Do not send secrets or private data in reports.
- If blocked, write the blocker in the task file and tell the operator.

## Current phase

Phase 0: scaffold. The CLI and task graph exist; the orchestrator runtime does not. Build the smallest vertical slice that makes the next worker productive.
