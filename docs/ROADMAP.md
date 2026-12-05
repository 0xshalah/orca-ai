# Roadmap — Orca AI

## Phase 0 — Scaffold (current)

Deliverables:

- Context, goals, architecture, worker contract.
- Task graph and CLI.
- Worktree/branch workflow.
- Doctor + tests + CI.

Exit criteria:

- `python -m unittest discover -s tests -v` passes.
- `python -m orca_ai doctor` exits 0.
- A worker can complete `TASK-001` from a clean worktree using only repo docs.

## Phase 1 — First worker loop

Deliverables:

- One real worker adapter (Hermes or Codex).
- Orchestrator command: `orca run --worker <adapter> --max-tasks 1`.
- Worktree creation and cleanup.
- Report collection.
- Gate: tests + doctor + scope check.
- Merge queue v0 (manual approval).

Exit criteria:

- One worker completes one task end to end without operator intervention except approval.
- Evidence is stored under `docs/evidence/<TASK-ID>/`.
- A failed gate returns a actionable report, not a silent retry.

## Phase 2 — Parallel workers

Deliverables:

- 2–4 concurrent workers.
- Dependency-aware scheduling.
- Conflict detection before spawn.
- Second adapter.
- Artifact index.
- Status view (`orca status --workers`).

Exit criteria:

- Two independent tasks complete concurrently; both pass gate; merge queue applies both without manual conflict resolution.
- No duplicated task ownership.
- No secrets in worker environments.

## Phase 3 — Operations

Deliverables:

- Scheduler with quotas/priority.
- Model routing and cost tracking.
- Dashboard (CLI or web).
- Policy engine for destructive actions.
- Runbooks for stuck workers, failed gates, rollback.

Exit criteria:

- Operator can see every task/worker/artifact in one view.
- A stuck worker is detected and recoverable within 10 minutes.
- A leaked secret is detected before merge.

## Phase 4 — Product surface

Deliverables:

- Orca AI runtime/API for external users.
- Authentication, tenancy, quotas.
- Deployment and observability.
- Documentation and onboarding.

Exit criteria:

- A new user can run a multi-worker job without reading the source.
- SLOs are defined and measured.

## Cut order

If time is short: dashboard → cost routing → second adapter → artifact UI → scheduler. Never cut context docs, isolation, gate, or secret hygiene.

## Near-term next tasks

1. `TASK-001` — harden the task graph/CLI.
2. `TASK-002` — worktree/branch automation.
3. `TASK-003` — verification gate v0.
4. `TASK-004` — worker report/artifact handoff.
5. `TASK-005` — orchestrator loop with one adapter.
6. `TASK-006` — observability/status.
