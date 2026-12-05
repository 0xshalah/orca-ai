# Contributing

Read `AGENTS.md` first. It is the worker contract.

## Quick checks

```bash
python -m unittest discover -s tests -v
python -m orca_ai doctor
```

## Workflow

1. Pick one task from `tasks/`.
2. Claim it with `python -m orca_ai claim <ID> --worker <name>`.
3. Work in an isolated worktree/branch.
4. Run acceptance and save evidence.
5. Mark `review`; a different person/worker reviews.
6. Operator merges after the gate.

Do not push to `main`, add dependencies, or commit secrets.
