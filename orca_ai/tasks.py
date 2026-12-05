from __future__ import annotations

import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
TASKS_DIR = ROOT / "tasks"
DOCS = ROOT / "docs"

VALID_STATUS = {"blocked", "ready", "in_progress", "review", "done"}
PRIORITY_ORDER = {"P0": 0, "P1": 1, "P2": 2}


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta: dict[str, Any] = {}
    for raw in parts[1].splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            inner = value[1:-1].strip()
            meta[key] = [x.strip().strip("'\"") for x in inner.split(",") if x.strip()] if inner else []
        elif value.lower() in ("true", "false"):
            meta[key] = value.lower() == "true"
        else:
            meta[key] = value.strip("'\"")
    return meta, parts[2]


def load_tasks() -> list[dict[str, Any]]:
    tasks: list[dict[str, Any]] = []
    if not TASKS_DIR.exists():
        return tasks
    for path in sorted(TASKS_DIR.glob("*.md")):
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8", errors="ignore"))
        if not meta.get("id"):
            continue
        meta["path"] = str(path)
        meta["body"] = body
        tasks.append(meta)
    return tasks


def by_id(tasks: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    return {str(t["id"]): t for t in tasks}


def deps_done(task: dict[str, Any], index: dict[str, dict[str, Any]]) -> bool:
    deps = task.get("depends_on") or []
    if isinstance(deps, str):
        deps = [deps]
    return all(str(index.get(str(dep), {}).get("status")) == "done" for dep in deps)


def ready_tasks(tasks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    index = by_id(tasks)
    out = [t for t in tasks if t.get("status") == "ready" and deps_done(t, index)]
    return sorted(out, key=lambda t: (PRIORITY_ORDER.get(str(t.get("priority")), 9), str(t["id"])))


def update_fields(task: dict[str, Any], **fields: str) -> None:
    path = Path(task["path"])
    text = path.read_text(encoding="utf-8", errors="ignore")
    for key, value in fields.items():
        pattern = rf"(?m)^{re.escape(key)}:\s*.*$"
        replacement = f"{key}: {value}"
        if re.search(pattern, text):
            text = re.sub(pattern, replacement, text, count=1)
        else:
            # insert before the closing frontmatter delimiter
            text = text.replace("\n---", f"\n{replacement}\n---", 1)
        task[key] = value
    path.write_text(text, encoding="utf-8")


def find(task_id: str) -> dict[str, Any]:
    for task in load_tasks():
        if str(task["id"]).upper() == task_id.upper():
            return task
    raise SystemExit(f"Task tidak ditemukan: {task_id}")


def doctor() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    required = [
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        DOCS / "CONTEXT.md",
        DOCS / "GOALS.md",
        DOCS / "ARCHITECTURE.md",
        DOCS / "WORKERS.md",
    ]
    for path in required:
        if not path.exists():
            errors.append(f"file wajib hilang: {path.relative_to(ROOT)}")

    tasks = load_tasks()
    if not tasks:
        errors.append("tidak ada task di tasks/")
        return errors, warnings

    ids = [str(t.get("id")) for t in tasks]
    for task_id in sorted({x for x in ids if ids.count(x) > 1}):
        errors.append(f"ID duplikat: {task_id}")

    index = by_id(tasks)
    for task in tasks:
        task_id = str(task.get("id"))
        status = str(task.get("status"))
        if status not in VALID_STATUS:
            errors.append(f"{task_id}: status tidak valid: {status}")
        if status == "in_progress" and not task.get("owner"):
            warnings.append(f"{task_id}: in_progress tanpa owner")
        deps = task.get("depends_on") or []
        if isinstance(deps, str):
            deps = [deps]
        for dep in deps:
            if str(dep) not in index:
                errors.append(f"{task_id}: dependency tidak ada: {dep}")
            if str(dep) == task_id:
                errors.append(f"{task_id}: dependency ke dirinya sendiri")

    # cycle detection
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visited:
            return
        if node in visiting:
            errors.append(f"dependency cycle terdeteksi di {node}")
            return
        visiting.add(node)
        deps = index[node].get("depends_on") or []
        if isinstance(deps, str):
            deps = [deps]
        for dep in deps:
            if str(dep) in index:
                visit(str(dep))
        visiting.remove(node)
        visited.add(node)

    for task_id in index:
        visit(task_id)

    if not (ROOT / "tests").exists():
        warnings.append("folder tests/ belum ada")

    return errors, warnings
