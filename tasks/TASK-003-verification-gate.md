---
id: TASK-003
title: Verification gate v0
status: blocked
owner: ""
priority: P0
depends_on: [TASK-001]
area: gate
---

# Goal

Create a deterministic gate that decides whether a worker branch is eligible for review.

## Context

A worker saying "done" is a claim. The gate runs the checks the repo can prove: tests, doctor, scope, secrets.

## Scope

- `orca_ai/gate.py` (new)
- `orca_ai/cli.py` (add `gate` command)
- `tests/test_gate.py`
- `docs/evidence/TASK-003/`

## Out of scope

- LLM reviewer.
- Automatic merge.
- Deployment.

## Requirements

1. `orca gate <branch>` checks:
   - branch exists and is not `main`;
   - `python -m unittest discover -s tests -v` exits 0;
   - `python -m orca_ai doctor` exits 0;
   - no `.env`, `*.pem`, `*.key`, or obvious token patterns in the diff;
   - only files in the task scope changed (best effort; report unknown files).
2. Output is machine-readable JSON and human-readable text.
3. Exit code 0 only when all checks pass.
4. A failed gate lists the exact failing command and its output tail.
5. Gate writes `docs/evidence/<ID>/gate.json`.

## Acceptance

```bash
python -m unittest discover -s tests -v
python -m orca_ai gate worker/test/TASK-001 --dry-run
```

Expected: tests pass; dry-run reports checks without writing; a deliberately broken branch exits 1.

## Evidence

- `docs/evidence/TASK-003/test.log`
- `docs/evidence/TASK-003/gate.json`
- `docs/evidence/TASK-003/report.md`

## Report

Include one passing and one failing gate run.
