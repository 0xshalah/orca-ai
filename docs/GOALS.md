# Goals — Orca AI

## North Star

**Four workers can work on one repository concurrently, with zero merge collisions, zero duplicated tasks, and verified handoffs.**

The operator should be able to answer, at any moment:

- What are we building and why?
- Which task is each worker doing?
- What is blocked, and by what?
- What evidence proves the work is real?
- What is the next highest-value task?

## P0 — Coordination MVP

Outcome: a single worker can pick a task, work in isolation, verify it, and hand it off without the operator reconstructing context.

1. **Durable context** — `docs/CONTEXT.md`, `docs/GOALS.md`, `AGENTS.md` are the source of truth.
2. **Task graph** — Markdown tasks with IDs, status, owner, priority, dependencies, scope, acceptance.
3. **CLI** — `context`, `goals`, `tasks`, `status`, `next`, `brief`, `claim`, `review`, `approve`, `release`, `sync`, `new-worker`, `doctor`.
4. **Isolation** — one branch/worktree per worker; no shared working tree.
5. **Verification** — every task has an acceptance command and evidence path.
6. **First vertical slice** — one real worker completes one real task end to end.

Exit test:

```bash
python -m unittest discover -s tests -v
python -m orca_ai doctor
```

Both exit 0, and a worker can complete `TASK-001` from a clean worktree using only the repo docs.

## P1 — Orchestrator and adapters

Outcome: the operator can spawn 2–4 workers from one command, and the system routes tasks without collisions.

1. Worker adapter interface (spawn, poll, collect, kill).
2. One working adapter first (Hermes or Codex), then a second.
3. Orchestrator loop: select task → create worktree → spawn worker → collect report → gate → merge queue.
4. Artifact store and evidence index.
5. Status view that reads task state and worker logs.
6. Failure handling: timeout, stuck worker, failed gate, conflict.

Exit test: two workers complete two independent tasks concurrently; both branches pass the gate; merge queue applies them without manual conflict resolution.

## P2 — Scale and operations

Outcome: the system is operable, observable, and safe beyond a demo.

1. Scheduler with quotas and priority.
2. Model routing and cost tracking.
3. Dashboard for tasks, workers, and evidence.
4. Policy engine for secrets, destructive actions, and approvals.
5. Metrics: time-to-first-task, merge conflict rate, rework rate, gate pass rate.
6. Runbooks for stuck workers, failed gates, and rollback.

## Success metrics

| Metric | Target (MVP) |
|---|---|
| Time from `next` to first commit | < 10 minutes |
| Merge conflict rate per task | 0 for scoped tasks |
| Duplicated task rate | 0 |
| Gate pass rate on first review | ≥ 70% |
| Tasks with acceptance evidence | 100% |
| Secrets in commits | 0 |
| Human interventions per 3 tasks | ≤ 1 |

## Non-goals

- Not a foundation model or a model provider.
- Not a chat UI or a general-purpose chatbot.
- Not a replacement for GitHub, Git, or CI.
- Not fully autonomous deployment without human approval.
- Not a plugin marketplace in Phase 0–1.
- Not a benchmark or leaderboard project.

## Cut order

If time is short, cut in this order:

1. Dashboard.
2. Cost/model routing.
3. Second worker adapter.
4. Artifact store UI.
5. Scheduler.

Never cut:

- Task graph and context docs.
- Worktree isolation.
- Verification gate.
- Secret hygiene.

## Definition of done for a task

A task is done only when:

- The acceptance command passes.
- The evidence is stored and linked.
- A different worker/operator has reviewed the diff.
- The task status is `done` in the task file.
- The report states what is proven and what is still a claim.
