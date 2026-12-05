# Context — Orca AI

## 1. What Orca AI is

Orca AI is a multi-worker AI system for software delivery. A human operator sets the outcome; a pool of specialized AI workers plan, research, build, review, and operate the system. The workers share one durable context: mission, goals, task graph, artifacts, and verification gates.

This repository is the operating workspace for building Orca AI. It is not just application code. It is the coordination substrate that lets many workers collaborate without losing context or stepping on each other.

## 2. The problem

Working with multiple coding agents today breaks in predictable ways:

- **Context loss.** Each agent starts with zero memory and invents missing facts.
- **Collisions.** Two agents edit the same file or install conflicting dependencies.
- **Duplicated work.** Two workers implement the same task in different branches.
- **Unverified claims.** An agent says "done" because the file was written, not because the flow works.
- **Review bottlenecks.** The human becomes the only integration point.
- **Secret leakage.** Agents paste tokens, cookies, or customer data into prompts or commits.

Orca AI exists to make multi-worker work **legible, isolated, and verifiable**.

## 3. Current state (Phase 0)

What exists:

- A Python stdlib CLI: `python -m orca_ai`.
- Markdown task files with frontmatter in `tasks/`.
- Commands: `context`, `goals`, `tasks`, `status`, `next`, `brief`, `claim`, `review`, `approve`, `release`, `sync`, `new-worker`, `doctor`.
- Worker rules in `AGENTS.md` and `docs/WORKERS.md`.
- Architecture, roadmap, ADRs, CI, and unit tests.

What does not exist yet:

- An orchestrator loop that spawns workers automatically.
- Adapters for Hermes, Codex, Claude Code, or opencode.
- Artifact store and evidence index.
- Dashboard, scheduler, quotas, or model routing.
- A production Orca AI runtime.

Do not describe the scaffold as a finished orchestrator. It is a coordination contract plus a CLI.

## 4. Actors

| Actor | Responsibility |
|---|---|
| Human operator | Sets goals, approves scope, reviews high-risk changes, merges to main. |
| Planner | Turns goals into a dependency-aware task graph. |
| Researcher | Gathers verified facts, APIs, constraints, prior art. |
| Builder | Implements one task in an isolated worktree. |
| Reviewer | Checks diff, acceptance commands, evidence, and regressions. |
| Operator worker | Runs verification, packaging, and operational checks. |

One person or agent can hold more than one role, but **one task has one owner** at a time.

## 5. Assumptions

These are working assumptions; correct them in `docs/DECISIONS.md` if they change.

- Host: Windows 10/11, Python 3.12, Git, GitHub CLI available.
- Workers are CLI agents with their own model credentials, run outside this repo.
- GitHub is the remote; `main` is protected by convention.
- The MVP uses **no external Python dependencies**; stdlib only.
- Task state lives in Markdown, not a database, until scale demands otherwise.
- Human approval is required for destructive, deploy, or secret-handling actions.

## 6. Constraints

- **No secrets in the repo.** No `.env`, tokens, cookies, API keys, or private data.
- **No direct pushes to main.** Workers use branches and worktrees.
- **One task per worker.** No multitasking inside a branch.
- **Deterministic acceptance.** "Works" is not done; a command with an exit code is.
- **Evidence over narrative.** Store command output and artifacts under `docs/evidence/`.
- **Small blast radius.** Touch only the files named in the task scope.

## 7. Glossary

- **Task** — a Markdown file in `tasks/` with frontmatter and a self-contained brief.
- **Claim** — a worker marking a task `in_progress` and taking ownership.
- **Worktree** — a separate Git working directory for one worker/branch.
- **Gate** — deterministic tests + review before merge.
- **Artifact** — a file produced as evidence: log, screenshot, JSON, benchmark.
- **Operator** — the human who approves merges and resolves conflicts.
- **Handoff** — a self-contained brief another worker can execute without the previous conversation.

## 8. Open questions

1. Which worker adapter is first: Hermes, Codex, Claude Code, or opencode?
2. Should task state move to SQLite when there are more than ~50 tasks?
3. What is the merge queue policy when two branches touch the same file?
4. Which artifacts must be committed vs stored externally?
5. What is the minimum human approval set for autonomous operation?
6. How do we measure "context completeness" across workers?
7. Do we need a dashboard in Phase 1, or is CLI + GitHub enough?

Record answers as ADRs in `docs/DECISIONS.md`; do not leave them implicit.
