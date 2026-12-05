from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import tasks as store

ROOT = store.ROOT


def read_doc(rel: str) -> str:
    path = ROOT / rel
    if not path.exists():
        return f"[missing: {rel}]"
    return path.read_text(encoding="utf-8", errors="ignore")


def cmd_context(_: argparse.Namespace) -> int:
    for rel in ("AGENTS.md", "docs/CONTEXT.md", "docs/GOALS.md"):
        print(f"\n{'=' * 78}\n# {rel}\n{'=' * 78}\n")
        print(read_doc(rel).rstrip())
    print("\n" + "=" * 78)
    print("Baca docs/ARCHITECTURE.md dan docs/WORKERS.md sebelum mulai.")
    return 0


def cmd_goals(_: argparse.Namespace) -> int:
    print(read_doc("docs/GOALS.md").rstrip())
    return 0


def cmd_tasks(_: argparse.Namespace) -> int:
    items = store.load_tasks()
    if not items:
        print("Tidak ada task.")
        return 0
    print(f"{'ID':<10} {'Status':<12} {'Owner':<18} {'Prio':<5} Area")
    print("-" * 78)
    for t in items:
        print(
            f"{str(t.get('id', '')):<10} {str(t.get('status', '')):<12} "
            f"{str(t.get('owner') or '-'):<18} {str(t.get('priority', '')):<5} {t.get('area', '')}"
        )
    return 0


def cmd_status(_: argparse.Namespace) -> int:
    items = store.load_tasks()
    counts: dict[str, int] = {}
    for t in items:
        counts[str(t.get("status"))] = counts.get(str(t.get("status")), 0) + 1
    print("Task board")
    print("----------")
    for status in ("blocked", "ready", "in_progress", "review", "done"):
        print(f"{status:<12} {counts.get(status, 0)}")
    print(f"{'total':<12} {len(items)}")
    active = [t for t in items if t.get("status") in ("in_progress", "review")]
    if active:
        print("\nAktif:")
        for t in active:
            print(f"  {t['id']}  {t.get('status'):<12} owner={t.get('owner') or '-'}")
    ready = store.ready_tasks(items)
    if ready:
        print("\nSiap dikerjakan:")
        for t in ready:
            print(f"  {t['id']}  {t.get('priority')}  {t.get('title')}")
    return 0


def cmd_next(args: argparse.Namespace) -> int:
    items = store.ready_tasks(store.load_tasks())
    if not items:
        print("Tidak ada task siap. Jalankan `python -m orca_ai sync` atau cek status.")
        return 1
    task = items[0]
    print(f"Next: {task['id']} — {task.get('title')}")
    print(f"Priority: {task.get('priority')}  Area: {task.get('area')}")
    if args.worker:
        print(f"\nClaim: python -m orca_ai claim {task['id']} --worker {args.worker}")
        print(f"Worktree: python -m orca_ai new-worker {args.worker} --task {task['id']}")
    print(f"\nBrief: python -m orca_ai brief {task['id']}")
    return 0


def cmd_brief(args: argparse.Namespace) -> int:
    task = store.find(args.task_id)
    print(f"# {task['id']} — {task.get('title')}\n")
    print(f"Status: {task.get('status')}  Owner: {task.get('owner') or '-'}  Priority: {task.get('priority')}")
    print(f"Dependencies: {task.get('depends_on') or []}")
    print(f"File: {task['path']}\n")
    print(task["body"].strip())
    return 0


def cmd_claim(args: argparse.Namespace) -> int:
    task = store.find(args.task_id)
    status = str(task.get("status"))
    owner = str(task.get("owner") or "")
    if status in ("done", "review"):
        print(f"{task['id']} sudah {status}; tidak bisa diklaim.", file=sys.stderr)
        return 1
    if status == "blocked":
        print(f"{task['id']} masih blocked; selesaikan dependency atau jalankan `sync`.", file=sys.stderr)
        return 1
    if status == "in_progress" and owner and owner != args.worker:
        print(f"{task['id']} sedang dikerjakan {owner}.", file=sys.stderr)
        return 1
    store.update_fields(task, status="in_progress", owner=args.worker)
    print(f"Claimed {task['id']} oleh {args.worker}.")
    print(f"Branch: worker/{args.worker}/{task['id']}")
    print(f"Worktree: ../orca-ai-workers/{args.worker}")
    print(f"Baca brief: python -m orca_ai brief {task['id']}")
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    task = store.find(args.task_id)
    if task.get("status") != "in_progress":
        print(f"{task['id']} bukan in_progress (status={task.get('status')}).", file=sys.stderr)
        return 1
    store.update_fields(task, status="review")
    print(f"{task['id']} -> review. Minta reviewer lain menjalankan acceptance.")
    return 0


def cmd_approve(args: argparse.Namespace) -> int:
    task = store.find(args.task_id)
    if task.get("status") != "review":
        print(f"{task['id']} bukan review (status={task.get('status')}).", file=sys.stderr)
        return 1
    store.update_fields(task, status="done")
    print(f"{task['id']} -> done.")
    return 0


def cmd_release(args: argparse.Namespace) -> int:
    task = store.find(args.task_id)
    store.update_fields(task, status="ready", owner="")
    print(f"{task['id']} -> ready, owner dikosongkan.")
    return 0


def cmd_sync(_: argparse.Namespace) -> int:
    items = store.load_tasks()
    index = store.by_id(items)
    changed = 0
    for task in items:
        if task.get("status") == "blocked" and store.deps_done(task, index):
            store.update_fields(task, status="ready")
            print(f"{task['id']} -> ready (dependency selesai)")
            changed += 1
    if not changed:
        print("Tidak ada task blocked yang dependency-nya selesai.")
    return 0


def cmd_new_worker(args: argparse.Namespace) -> int:
    task = store.find(args.task_id)
    print("Jalankan dari root repo:")
    print(f"  git worktree add ../orca-ai-workers/{args.name} -b worker/{args.name}/{task['id']}")
    print(f"  cd ../orca-ai-workers/{args.name}")
    print(f"  python -m orca_ai brief {task['id']}")
    print("\nSatu worker = satu task = satu branch. Jangan pakai worktree yang sama untuk task lain.")
    return 0


def cmd_doctor(_: argparse.Namespace) -> int:
    errors, warnings = store.doctor()
    print(f"root: {ROOT}")
    print(f"tasks: {len(store.load_tasks())}")
    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}")
    if errors:
        print(f"\n{len(errors)} error.")
        return 1
    print("\nOK — konteks, task graph, dan dependency valid.")
    return 0


def cmd_where(_: argparse.Namespace) -> int:
    print(ROOT)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="orca", description="Orca AI multi-worker workspace")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("context", help="Print AGENTS + CONTEXT + GOALS")
    p.set_defaults(func=cmd_context)

    p = sub.add_parser("goals", help="Print docs/GOALS.md")
    p.set_defaults(func=cmd_goals)

    p = sub.add_parser("tasks", help="List tasks")
    p.set_defaults(func=cmd_tasks)

    p = sub.add_parser("status", help="Task board summary")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("next", help="Print next ready task")
    p.add_argument("--worker", default=None)
    p.set_defaults(func=cmd_next)

    p = sub.add_parser("brief", help="Print one task brief")
    p.add_argument("task_id")
    p.set_defaults(func=cmd_brief)

    p = sub.add_parser("claim", help="Claim a task")
    p.add_argument("task_id")
    p.add_argument("--worker", required=True)
    p.set_defaults(func=cmd_claim)

    p = sub.add_parser("review", help="Mark task ready for review")
    p.add_argument("task_id")
    p.set_defaults(func=cmd_review)

    p = sub.add_parser("approve", help="Approve a reviewed task")
    p.add_argument("task_id")
    p.set_defaults(func=cmd_approve)

    p = sub.add_parser("release", help="Return task to ready")
    p.add_argument("task_id")
    p.set_defaults(func=cmd_release)

    p = sub.add_parser("sync", help="Unblock tasks whose dependencies are done")
    p.set_defaults(func=cmd_sync)

    p = sub.add_parser("new-worker", help="Print worktree/branch commands for a worker")
    p.add_argument("name")
    p.add_argument("--task", required=True)
    p.set_defaults(func=cmd_new_worker)

    p = sub.add_parser("doctor", help="Validate docs/tasks/dependencies")
    p.set_defaults(func=cmd_doctor)

    p = sub.add_parser("where", help="Print repo root")
    p.set_defaults(func=cmd_where)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
