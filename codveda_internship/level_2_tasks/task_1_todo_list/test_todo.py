"""
Unit tests for the To-Do list application state management.
Python Version: 3.12+
"""

import tempfile
import unittest
from pathlib import Path
from todo import TaskManager, Task


class TestTaskManager(unittest.TestCase):
    """
    Test suite for To-Do application operations.
    """

    def setUp(self) -> None:
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.temp_db_path = Path(self.temp_db.name)
        # Close the file handle to prevent file locking on Windows
        self.temp_db.close()
        self.manager = TaskManager(self.temp_db_path)

    def tearDown(self) -> None:
        if self.temp_db_path.exists():
            self.temp_db_path.unlink()

    def test_add_task(self) -> None:
        task = self.manager.add_task("Buy groceries", "Milk and Eggs")
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk and Eggs")
        self.assertFalse(task.completed)

    def test_add_empty_task_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            self.manager.add_task("")

    def test_edit_task(self) -> None:
        task = self.manager.add_task("Read book")
        success = self.manager.edit_task(task.id, title="Read Python Book", description="Chapter 5")
        self.assertTrue(success)
        self.assertEqual(task.title, "Read Python Book")
        self.assertEqual(task.description, "Chapter 5")

    def test_delete_task(self) -> None:
        task1 = self.manager.add_task("Task 1")
        task2 = self.manager.add_task("Task 2")
        self.assertEqual(len(self.manager.tasks), 2)

        success = self.manager.delete_task(task1.id)
        self.assertTrue(success)
        self.assertEqual(len(self.manager.tasks), 1)
        self.assertIsNone(self.manager.find_task_by_id(task1.id))

    def test_mark_completed(self) -> None:
        task = self.manager.add_task("Submit Assignment")
        self.assertFalse(task.completed)

        success = self.manager.mark_completed(task.id, True)
        self.assertTrue(success)
        self.assertTrue(task.completed)

    def test_search_tasks(self) -> None:
        self.manager.add_task("Study Data Structures", "Learn stack and queues")
        self.manager.add_task("Practice Python coding", "Solve daily questions")
        self.manager.add_task("Read news", "Check today's technology feed")

        results = self.manager.search_tasks("python")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Practice Python coding")

        results = self.manager.search_tasks("structures")
        self.assertEqual(len(results), 1)

        results = self.manager.search_tasks("NotPresent")
        self.assertEqual(len(results), 0)


if __name__ == "__main__":
    unittest.main()
