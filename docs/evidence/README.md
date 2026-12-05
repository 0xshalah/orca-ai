# Evidence

Every completed task stores its proof here:

```
docs/evidence/<TASK-ID>/
  report.md       worker report
  test.log        acceptance command output
  smoke.json      HTTP/CLI smoke result
  screenshot.png  UI evidence (optional)
  manifest.json   file hashes (TASK-004+)
```

## Rules

- No secrets: no `.env`, tokens, cookies, API keys, or personal data.
- Logs must include the command, timestamp, and exit code.
- A screenshot alone is not proof of behavior; pair it with a command or HTTP status.
- Large binaries should be stored outside Git; link them from the report.
- Evidence is immutable after review; add a new file rather than rewriting history.
