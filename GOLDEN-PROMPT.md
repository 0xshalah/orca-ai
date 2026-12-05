# GOLDEN-PROMPT — first Orca AI builder

You are the first builder for **Orca AI**, a multi-worker AI workspace. You start with zero context. This file is self-contained; read it fully before touching code.

## Mission

Make the Phase 0 scaffold usable by a real worker: a worker can claim one task, work in an isolated worktree, run deterministic acceptance, and hand off evidence without the operator reconstructing context.

Do **not** build the full orchestrator yet. Build the smallest vertical slice that makes the next worker productive.

## Verified facts (checked 2026-12-05)

- Repo root is the current directory.
- Python 3.12 is available; package uses stdlib only.
- CLI entrypoint: `python -m orca_ai`.
- Tests: `python -m unittest discover -s tests -v`.
- Doctor: `python -m orca_ai doctor`.
- Task store: `tasks/*.md` with frontmatter.
- Six tasks exist: TASK-001 (ready), TASK-002..006 (blocked by dependencies).
- No external Python dependencies are installed or required.
- Git is initialized; `main` is the base branch.

If any of these is false, stop and report the mismatch instead of inventing a workaround.

## Current state

What exists:

- `orca_ai/tasks.py` — frontmatter parser, task loader, dependency checks, doctor.
- `orca_ai/cli.py` — context/goals/tasks/status/next/brief/claim/review/approve/release/sync/new-worker/doctor.
- `tests/test_tasks.py`, `tests/test_cli.py` — unit/integration tests.
- Docs: context, goals, architecture, workers, roadmap, ADRs.
- Six task files.

What does not exist:

- Real worktree creation (only prints commands).
- Gate command.
- Worker report/artifact generator.
- Orchestrator/adapter.
- Dashboard.

Do not claim these exist.

## Scope of this handoff

Execute **TASK-001 only**:

1. Harden `orca_ai/tasks.py` and `orca_ai/cli.py`.
2. Make `doctor` detect duplicate IDs, missing deps, cycles, invalid status, and `in_progress` without owner.
3. Make `claim` refuse another worker's task; same owner is idempotent.
4. Make `sync` unblock only when all deps are `done`.
5. Make `next` never return a task with unmet deps.
6. Keep commands working from any current directory.
7. Add tests for each behavior.
8. Save evidence under `docs/evidence/TASK-001/`.

Do not modify task IDs, dependency graph, or docs outside the task scope.

## Non-negotiables

- Stdlib only. No new dependencies.
- Do not push to `main`; work on `worker/<name>/TASK-001`.
- Do not touch files outside TASK-001 scope.
- No secrets, `.env`, tokens, cookies, or personal data.
- Every behavior change has a test.
- Report claims vs proofs separately.

## Phase order

1. Read `python -m orca_ai context`, `docs/ARCHITECTURE.md`, `docs/WORKERS.md`, `tasks/TASK-001-*.md`.
2. Reproduce the current behavior: run tests, `doctor`, `tasks`, `next`.
3. Implement the smallest changes to satisfy TASK-001.
4. Add regression tests for duplicate ID, missing dep, cycle, invalid status, double claim, and blocked sync.
5. Run acceptance; save logs.
6. Commit with `feat(TASK-001): ...`.
7. Mark `review`; do not approve your own work.

## Acceptance (exact)

```bash
python -m unittest discover -s tests -v
python -m orca_ai doctor
python -m orca_ai tasks
python -m orca_ai next
```

Expected:

- Tests pass with a count.
- `doctor` exits 0 on the clean repo.
- `tasks` lists TASK-001..TASK-006.
- `next` returns TASK-001.
- A deliberately broken fixture makes `doctor` exit 1 with a specific error.

## Report-back contract

Write `docs/evidence/TASK-001/report.md` using `templates/worker-report.md`:

- Branch and base commit.
- Files changed.
- Acceptance commands + results.
- Evidence paths.
- What is proven vs still a claim.
- Any follow-up task.

Stop after TASK-001 and report. Do not start TASK-002.
