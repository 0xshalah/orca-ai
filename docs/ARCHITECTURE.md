# Architecture — Orca AI

## 1. Design principles

1. **The repo is the message bus.** Durable context lives in files, not in a chat session or an agent's memory.
2. **One task, one owner, one branch.** Isolation is cheaper than conflict resolution.
3. **Deterministic gates before judgment.** Tests first; reviewer opinion second.
4. **Small blast radius.** A task names the files it may touch.
5. **Evidence over narrative.** A claim without a command/output/artifact is not done.
6. **Human approval for irreversible actions.** Deploy, delete, rotate secrets, merge to main.

## 2. Components

### 2.1 `orca` CLI (exists)

Python stdlib CLI at `orca_ai/`. It reads the repo, prints context/goals/tasks, mutates task ownership, and checks the graph. It is the operator's and worker's primary interface.

Commands:

| Command | Purpose |
|---|---|
| `context` | Print `docs/CONTEXT.md` + `docs/GOALS.md`. |
| `goals` | Print `docs/GOALS.md`. |
| `tasks` | List tasks with status, owner, priority, deps. |
| `status` | Counts by status + ready/blocked. |
| `next` | First ready task with satisfied dependencies. |
| `brief ID` | Print one task file. |
| `claim ID --worker N` | Set `in_progress`, owner. |
| `review ID` | Set `review`. |
| `approve ID` | Set `done`. |
| `release ID` | Set `ready`, clear owner. |
| `sync` | Unblock tasks whose dependencies are done. |
| `new-worker N --task ID` | Print worktree/branch commands. |
| `doctor` | Validate docs, task IDs, deps, cycles, statuses. |

### 2.2 Task store (exists)

`tasks/*.md` with YAML-like frontmatter:

```yaml
---
id: TASK-001
title: Harden the task graph
status: ready        # blocked | ready | in_progress | review | done
owner: ""
priority: P0
depends_on: []
area: cli
---
```

The body is a self-contained brief: goal, context, scope, out_of_scope, acceptance, evidence, report.

### 2.3 Worker manager (partly exists)

Phase 0: `new-worker` prints the commands; the operator runs them.

Target:

```bash
git worktree add ../orca-ai-workers/<worker> -b worker/<worker>/<TASK-ID>
cd ../orca-ai-workers/<worker>
python -m orca_ai brief <TASK-ID>
```

Rules:

- One worktree per worker.
- One branch per task.
- Rebase before review.
- Never force-push `main`.
- Delete the worktree after merge.

### 2.4 Orchestrator (future)

Loop:

1. Read ready tasks.
2. Pick highest priority unowned task.
3. Claim it.
4. Create worktree.
5. Spawn worker adapter with the task brief.
6. Poll until exit/timeout.
7. Collect report + evidence.
8. Run gate.
9. Put branch in merge queue.
10. Update task status.

The orchestrator must be crash-safe: a claimed task with a dead worker is recoverable via `release`.

### 2.5 Verification gate (future)

Deterministic checks:

- Task acceptance commands.
- Repository tests.
- `orca doctor`.
- Secret scan.
- Scope diff check (only allowed files changed).

Review layer:

- A different worker/operator reviews the diff and evidence.
- Reviewer verdict: `APPROVE`, `REQUEST_CHANGES`, `REJECT`.

The gate is not an LLM-only judgment. Tests run first.

### 2.6 Artifact store (future)

Artifacts live under `docs/evidence/<TASK-ID>/`:

- `report.md` — worker report.
- `test.log` — command output.
- `smoke.json` — HTTP/CLI result.
- `screenshot.png` — UI evidence.
- `diff.patch` — optional.

Every artifact is referenced from the task report. Large binaries are kept out of Git or stored in a release/artifact bucket.

### 2.7 Observability (future)

- Task board: counts, ready/blocked, age.
- Worker status: running, idle, failed, timed out.
- Gate status: pass/fail, failing command.
- Cost/token usage per worker.
- Merge queue depth and conflicts.

Phase 0 uses CLI + GitHub; no dashboard.

## 3. Data model

### Task

| Field | Type | Notes |
|---|---|---|
| `id` | string | `TASK-NNN`, unique. |
| `title` | string | Short imperative. |
| `status` | enum | blocked/ready/in_progress/review/done. |
| `owner` | string | Worker name; empty if unowned. |
| `priority` | enum | P0/P1/P2. |
| `depends_on` | list | Task IDs that must be `done`. |
| `area` | string | cli/orchestrator/gate/artifacts/ops. |
| `scope` | body | Files/directories the worker may touch. |
| `acceptance` | body | Commands that define done. |

### Worker report

- Task ID, branch, worker name.
- Files changed.
- Acceptance commands + results.
- Evidence paths.
- Risks/limitations.
- Follow-up tasks.

### Gate result

- Task ID, branch, commit SHA.
- Tests: pass/fail + count.
- Doctor: pass/fail.
- Secret scan: pass/fail.
- Scope check: pass/fail.
- Reviewer verdict.

## 4. Concurrency rules

- A task has at most one owner.
- Two workers must not share a worktree.
- If two tasks need the same file, split the file or serialize the tasks.
- The merge queue is FIFO by gate pass time, but P0 first.
- A failed gate returns the task to `in_progress` with a report; it does not silently retry.

## 5. Stack decisions

- Python 3.12, stdlib only for Phase 0–1.
- Markdown + frontmatter for tasks; no database until scale demands it.
- Git worktrees + branches for isolation.
- GitHub Actions for CI.
- Future: SQLite for task/artifact index, FastAPI only if a dashboard needs it.

## 6. Security and secrets

- No `.env`, tokens, cookies, keys, or personal data in the repo.
- Worker prompts must not contain secrets.
- Destructive actions require explicit operator approval.
- The orchestrator runs with least privilege; no broad GitHub token in worker environments.
- If a secret leaks, rotate it first, then clean history.

## 7. Open architecture questions

1. Where does the orchestrator live: CLI process, long-running service, or GitHub Actions?
2. How do workers report progress without a shared database?
3. What is the merge queue implementation for Phase 1?
4. Which adapter interface is stable across Hermes/Codex/Claude Code/opencode?
5. How do we detect a worker that is "running" but stuck?
6. When does Markdown task state stop scaling?

Answer with ADRs in `docs/DECISIONS.md`.
