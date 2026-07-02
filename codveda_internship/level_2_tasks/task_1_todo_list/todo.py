"""
Module: todo.py
Description: A production-quality, PEP 8 compliant To-Do List Manager.
Uses JSON storage for data persistence, allows CRUD operations, search filters, and status modifications.
Python Version: 3.12+
"""

from datetime import datetime
import json
from pathlib import Path
import sys
from typing import Any, Dict, List, Optional


class Task:
    """
    Represents an individual Task.
    """

    def __init__(
        self,
        task_id: int,
        title: str,
        description: str = "",
        completed: bool = False,
        created_at: Optional[str] = None,
    ) -> None:
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self) -> Dict[str, Any]:
        """Convert task object to dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Instantiate a Task from a dictionary representation."""
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            created_at=data.get("created_at"),
        )


class TaskManager:
    """
    Manages task collections, loading, saving, and CRUD actions.
    """

    def __init__(self, storage_path: str | Path = "tasks.json") -> None:
        self.storage_path = Path(storage_path)
        self.tasks: List[Task] = []
        self.load_tasks()

    def load_tasks(self) -> None:
        """
        Loads tasks from the JSON storage file.
        Gracefully handles empty or corrupted files.
        """
        if not self.storage_path.exists() or self.storage_path.stat().st_size == 0:
            self.tasks = []
            return

        try:
            with open(self.storage_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                if isinstance(data, list):
                    self.tasks = [Task.from_dict(item) for item in data]
                else:
                    self.tasks = []
        except (json.JSONDecodeError, KeyError, PermissionError) as e:
            # Re-initialize to empty and warn if JSON is invalid or locked
            print(f"Warning: Failed to load tasks. Corrupt or unreadable JSON file: {e}")
            self.tasks = []

    def save_tasks(self) -> None:
        """Saves current task list to JSON storage."""
        try:
            with open(self.storage_path, "w", encoding="utf-8") as file:
                json.dump([task.to_dict() for task in self.tasks], file, indent=4)
        except PermissionError as e:
            print(f"Error: Storage write permission denied: {e}")

    def get_next_id(self) -> int:
        """Generates the next unique integer task ID."""
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task to the list."""
        if not title.strip():
            raise ValueError("Task title cannot be empty.")
        task = Task(self.get_next_id(), title.strip(), description.strip())
        self.tasks.append(task)
        self.save_tasks()
        return task

    def edit_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Modify fields of an existing task."""
        task = self.find_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            if not title.strip():
                raise ValueError("Updated task title cannot be empty.")
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()

        self.save_tasks()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        task = self.find_task_by_id(task_id)
        if not task:
            return False
        self.tasks.remove(task)
        self.save_tasks()
        return True

    def mark_completed(self, task_id: int, completed: bool = True) -> bool:
        """Toggle task completed status."""
        task = self.find_task_by_id(task_id)
        if not task:
            return False
        task.completed = completed
        self.save_tasks()
        return True

    def find_task_by_id(self, task_id: int) -> Optional[Task]:
        """Search and return a task by its ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def search_tasks(self, query: str) -> List[Task]:
        """Search tasks by title or description matching keyword."""
        query_lower = query.lower()
        return [
            task for task in self.tasks
            if query_lower in task.title.lower() or query_lower in task.description.lower()
        ]


class TodoCLI:
    """
    Interactive Terminal GUI for running TaskManager operations.
    """

    def __init__(self) -> None:
        # Save JSON file in the same directory as the script
        db_path = Path(__file__).parent / "tasks.json"
        self.manager = TaskManager(db_path)

    def display_tasks(self, task_list: List[Task], title_msg: str = "CURRENT TASKS") -> None:
        """Print a structured representation of the provided tasks list."""
        print("\n" + "=" * 65)
        print(f"                     {title_msg}                     ")
        print("=" * 65)
        print(f"{'ID':<5} | {'Title':<20} | {'Status':<10} | {'Description':<20}")
        print("-" * 65)
        if not task_list:
            print("No tasks found.")
        else:
            for task in task_list:
                status = "[x] Done" if task.completed else "[ ] Pending"
                desc = task.description if len(task.description) <= 20 else task.description[:17] + "..."
                print(f"{task.id:<5} | {task.title[:20]:<20} | {status:<10} | {desc:<20}")
        print("=" * 65)

    def get_int_input(self, prompt: str) -> int:
        """Read and validate integer CLI input."""
        while True:
            try:
                return int(input(prompt).strip())
            except ValueError:
                print("Invalid input! Please enter a valid numeric ID.")

    def run(self) -> None:
        """Run CLI loop."""
        while True:
            print("\n--- TO-DO LIST MENU ---")
            print("1. View Tasks")
            print("2. Add Task")
            print("3. Edit Task")
            print("4. Delete Task")
            print("5. Mark Task Completed")
            print("6. Search Tasks")
            print("7. Exit")

            choice = input("Enter choice (1-7): ").strip()
            try:
                match choice:
                    case "1":
                        self.display_tasks(self.manager.tasks)
                    case "2":
                        title = input("Enter task title: ")
                        desc = input("Enter task description (optional): ")
                        task = self.manager.add_task(title, desc)
                        print(f"Task '{task.title}' added successfully with ID {task.id}.")
                    case "3":
                        self.display_tasks(self.manager.tasks, "SELECT TASK TO EDIT")
                        task_id = self.get_int_input("Enter ID of task to edit: ")
                        task = self.manager.find_task_by_id(task_id)
                        if not task:
                            print("Error: Task ID not found.")
                            continue
                        new_title = input(f"Enter new title (press Enter to keep '{task.title}'): ").strip()
                        new_desc = input(f"Enter new description (press Enter to keep '{task.description}'): ").strip()

                        title_param = new_title if new_title else None
                        desc_param = new_desc if new_desc else None

                        self.manager.edit_task(task_id, title=title_param, description=desc_param)
                        print(f"Task ID {task_id} updated successfully.")
                    case "4":
                        self.display_tasks(self.manager.tasks, "SELECT TASK TO DELETE")
                        task_id = self.get_int_input("Enter ID of task to delete: ")
                        if self.manager.delete_task(task_id):
                            print("Task deleted successfully.")
                        else:
                            print("Error: Task ID not found.")
                    case "5":
                        self.display_tasks(self.manager.tasks, "SELECT TASK TO COMPLETE")
                        task_id = self.get_int_input("Enter ID of task to mark completed: ")
                        if self.manager.mark_completed(task_id, True):
                            print("Task marked as completed.")
                        else:
                            print("Error: Task ID not found.")
                    case "6":
                        query = input("Enter keyword to search tasks: ")
                        results = self.manager.search_tasks(query)
                        self.display_tasks(results, f"SEARCH RESULTS FOR '{query}'")
                    case "7":
                        print("Exiting To-Do Manager. Save complete!")
                        break
                    case _:
                        print("Invalid choice! Choose between 1 and 7.")
            except ValueError as e:
                print(f"Validation Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")


def main() -> None:
    """Application entry point."""
    try:
        cli = TodoCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nTo-Do app closed by interrupt signal. Exiting.")
        sys.exit(0)


if __name__ == "__main__":
    main()
