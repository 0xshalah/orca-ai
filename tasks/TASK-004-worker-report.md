---
id: TASK-004
title: Worker report and artifact handoff
status: blocked
owner: ""
priority: P1
depends_on: [TASK-002, TASK-003]
area: artifacts
---

# Goal

Make a worker's handoff reproducible from files alone.

## Context

Workers produce prose, logs, screenshots, and diffs in different places. Reviewers cannot reconstruct what happened. This task standardizes the report and evidence layout.

## Scope

- `orca_ai/report.py` (new)
- `orca_ai/cli.py` (add `report` command)
- `templates/worker-report.md`
- `docs/evidence/README.md`
- `tests/test_report.py`
- `docs/evidence/TASK-004/`

## Out of scope

- Uploading artifacts to external storage.
- Dashboard rendering.
- Reviewer LLM.

## Requirements

1. `orca report <TASK-ID>` creates `docs/evidence/<ID>/report.md` from the template.
2. It rejects a report missing task ID, branch, acceptance command, or evidence path.
3. It writes `docs/evidence/<ID>/manifest.json` with file hashes.
4. It never copies secrets; scan for `.env`, `*.key`, `*.pem`, `ghp_`, `sk-`.
5. `orca report --check <ID>` exits 1 if the report is incomplete.

## Acceptance

```bash
python -m unittest discover -s tests -v
python -m orca_ai report TASK-001
python -m orca_ai report --check TASK-001
```

Expected: template created; check reports missing fields until filled; no secrets in manifest.

## Evidence

- `docs/evidence/TASK-004/test.log`
- `docs/evidence/TASK-004/manifest.json`
- `docs/evidence/TASK-004/report.md`

## Report

Include one complete and one incomplete report check.
