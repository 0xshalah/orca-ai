import tempfile
import unittest
from pathlib import Path

from orca_ai import tasks


class TestFrontmatter(unittest.TestCase):
    def test_parse_list_and_strings(self) -> None:
        text = """---
id: TASK-999
status: ready
depends_on: [TASK-001, TASK-002]
owner: ""
---
Body here.
"""
        meta, body = tasks.parse_frontmatter(text)
        self.assertEqual(meta["id"], "TASK-999")
        self.assertEqual(meta["depends_on"], ["TASK-001", "TASK-002"])
        self.assertEqual(meta["owner"], "")
        self.assertIn("Body here.", body)

    def test_missing_frontmatter(self) -> None:
        meta, body = tasks.parse_frontmatter("hello")
        self.assertEqual(meta, {})
        self.assertEqual(body, "hello")


class TestTaskGraph(unittest.TestCase):
    def test_doctor_clean(self) -> None:
        errors, _warnings = tasks.doctor()
        self.assertEqual(errors, [], f"doctor errors: {errors}")

    def test_next_is_task_001(self) -> None:
        ready = tasks.ready_tasks(tasks.load_tasks())
        self.assertTrue(ready)
        self.assertEqual(str(ready[0]["id"]), "TASK-001")

    def test_blocked_dependency_not_ready(self) -> None:
        items = tasks.load_tasks()
        index = tasks.by_id(items)
        task_002 = index["TASK-002"]
        self.assertFalse(tasks.deps_done(task_002, index))

    def test_dependency_done(self) -> None:
        task = {"depends_on": ["TASK-001"]}
        index = {"TASK-001": {"status": "done"}}
        self.assertTrue(tasks.deps_done(task, index))


class TestUpdateFields(unittest.TestCase):
    def test_update_status_and_owner(self) -> None:
        text = """---
id: TASK-999
status: ready
owner: ""
---
Body.
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "TASK-999.md"
            path.write_text(text, encoding="utf-8")
            task = {"id": "TASK-999", "path": str(path), "status": "ready", "owner": ""}
            tasks.update_fields(task, status="in_progress", owner="builder-1")
            written = path.read_text(encoding="utf-8")
            self.assertIn("status: in_progress", written)
            self.assertIn("owner: builder-1", written)
            self.assertEqual(task["owner"], "builder-1")


if __name__ == "__main__":
    unittest.main()
