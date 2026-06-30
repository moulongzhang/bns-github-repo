import importlib.util
import os
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
TASK_PATH = REPO_ROOT / "task.py"


class TaskCliTests(unittest.TestCase):
    def setUp(self):
        fd, temp_path_str = tempfile.mkstemp(prefix="bns-tasks-", suffix=".json")
        os.close(fd)
        os.remove(temp_path_str)
        self.temp_path = Path(temp_path_str)
        os.environ["BNS_TASKS_FILE"] = temp_path_str
        self.task = self._load_module()

    def tearDown(self):
        if "BNS_TASKS_FILE" in os.environ:
            del os.environ["BNS_TASKS_FILE"]
        if self.temp_path.exists():
            self.temp_path.unlink()

    def _load_module(self):
        module_name = f"task_under_test_{id(self)}"
        spec = importlib.util.spec_from_file_location(module_name, TASK_PATH)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)
        return module

    def test_load_tasks_returns_empty_list_when_file_missing(self):
        self.assertEqual(self.task.load_tasks(), [])

    def test_save_and_load_round_trip_preserves_japanese_title(self):
        tasks = [
            {
                "id": 1,
                "title": "日本語タスク",
                "done": False,
                "created_at": "2024-01-01T00:00:00+00:00",
            }
        ]
        self.task.save_tasks(tasks)
        self.assertEqual(self.task.load_tasks(), tasks)

    def test_next_id_uses_one_for_empty_tasks_and_increments_for_existing(self):
        self.assertEqual(self.task.next_id([]), 1)
        self.assertEqual(self.task.next_id([{"id": 3}]), 4)

    def test_cmd_add_persists_task_and_cmd_list_returns_zero_for_empty(self):
        self.assertEqual(self.task.cmd_list(), 0)
        self.assertEqual(self.task.cmd_add("新規タスク"), 0)
        tasks = self.task.load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["title"], "新規タスク")
        self.assertFalse(tasks[0]["done"])
        self.assertEqual(tasks[0]["id"], 1)

    def test_cmd_done_marks_task_as_done(self):
        self.task.cmd_add("完了タスク")
        task_id = self.task.load_tasks()[0]["id"]
        self.assertEqual(self.task.cmd_done(task_id), 0)
        self.assertTrue(self.task.load_tasks()[0]["done"])

    def test_cmd_done_returns_1_for_missing_id(self):
        self.assertEqual(self.task.cmd_done(999), 1)

    def test_cmd_delete_removes_task(self):
        self.task.cmd_add("削除タスク")
        task_id = self.task.load_tasks()[0]["id"]
        self.assertEqual(self.task.cmd_delete(task_id), 0)
        self.assertEqual(self.task.load_tasks(), [])

    def test_cmd_delete_returns_1_for_missing_id(self):
        self.assertEqual(self.task.cmd_delete(999), 1)


if __name__ == "__main__":
    unittest.main()
