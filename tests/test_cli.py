import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "orca_ai", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


class TestCli(unittest.TestCase):
    def test_goals(self) -> None:
        proc = run("goals")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("North Star", proc.stdout)

    def test_doctor(self) -> None:
        proc = run("doctor")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("OK", proc.stdout)

    def test_tasks_lists_all(self) -> None:
        proc = run("tasks")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for task_id in ("TASK-001", "TASK-002", "TASK-003", "TASK-004", "TASK-005", "TASK-006"):
            self.assertIn(task_id, proc.stdout)

    def test_next_returns_task_001(self) -> None:
        proc = run("next")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("TASK-001", proc.stdout)

    def test_brief(self) -> None:
        proc = run("brief", "TASK-001")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("Harden", proc.stdout)


if __name__ == "__main__":
    unittest.main()
