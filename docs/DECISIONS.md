# Decisions — ADR log

Format: one decision per section. Status: proposed | accepted | superseded.

## ADR-001 — Markdown task files are the source of truth

Status: accepted (Phase 0)

Context: multiple workers need a durable, diffable task graph without a database.

Decision: tasks live in `tasks/*.md` with frontmatter; the CLI reads and mutates them.

Consequences: easy to review and merge; no concurrent write safety at scale. Revisit at ~50 tasks or when two orchestrators run concurrently.

## ADR-002 — Git worktrees for worker isolation

Status: accepted

Context: multiple agents editing one working tree cause collisions and dirty staging.

Decision: one worktree + branch per worker/task; workers never share a checkout.

Consequences: disk usage and setup overhead; clean isolation and simple cleanup.

## ADR-003 — Python stdlib CLI for Phase 0–1

Status: accepted

Context: the scaffold must run on Windows with minimal setup and no dependency drift.

Decision: `orca_ai` uses only the Python standard library; tests use `unittest`.

Consequences: fewer features; faster onboarding and fewer supply-chain risks.

## ADR-004 — Deterministic gate before reviewer judgment

Status: accepted

Context: LLM reviewers can be convinced by plausible prose.

Decision: run tests/doctor/secret scan/scope check first; reviewer sees the results.

Consequences: slower per-task loop; fewer false "done" claims.

## ADR-005 — Human approval for irreversible actions

Status: accepted

Context: autonomous agents can delete, deploy, or leak secrets.

Decision: merge to main, deploy, destructive file operations, and secret rotation require explicit operator approval.

Consequences: not fully autonomous; safe by default.

## ADR-006 — One task per worker

Status: accepted

Context: context switching and multi-task branches create merge conflicts.

Decision: a worker owns one task and one branch at a time.

Consequences: more workers needed for parallelism; predictable diffs.

## Open decisions

- First worker adapter.
- Merge queue implementation.
- Task store migration to SQLite.
- Artifact storage policy.
- Dashboard timing.
