# Task 1: To-Do List Application

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **To-Do List Application** is a command-line interface CRUD utility that allows users to create, read, update, and delete daily tasks. The task records are persisted in a JSON file database, featuring full word indexing search, completion status toggling, and clean formatting.

## 2. Problem Statement
CLI to-do applications are often transient (losing states on exit), lack task editing mechanics, or handle file read/write exceptions poorly (corrupting data). This project solves these challenges by providing persistent JSON structures, file-lock handling, duplicate task id avoidance, and inline updating.

## 3. Objectives
- Establish JSON state serialization.
- Implement CRUD operations for records containing titles, descriptions, stamps, and flags.
- Create multi-criteria pattern searches.
- Safeguard files against concurrency errors or empty/malformed databases.

## 4. Features
- **JSON Persistent Store**: Automatically saves task states to `tasks.json`.
- **Search Engine**: Searches task names or descriptions using substring matches.
- **Completion States**: Allows markings like Pending (`☐`) or Completed (`✓`).
- **Flexible Editor**: Allows editing only specific fields (e.g. updating description while leaving title unchanged).

## 5. Technologies Used
- **Language**: Python 3.12+
- **Standard Library Modules**: `json`, `datetime`, `pathlib`, `sys`, `typing`, `unittest`, `tempfile`

## 6. Folder Structure
```text
task_1_todo_list/
├── todo.py                # Main application file
├── test_todo.py           # Unit test suite
└── README.md              # Project documentation
```

## 7. Complete Source Code
Can be viewed in [todo.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_2_tasks/task_1_todo_list/todo.py).

## 8. Line-by-line Explanation
- **Lines 13-46 (`Task` model class)**: Models individual entities, mapping attributes to JSON structures using `.to_dict()` and `.from_dict()`.
- **Lines 49-140 (`TaskManager` state controller)**:
  - **`load_tasks` / `save_tasks`**: Manages opening, encoding, parsing, formatting, and locking JSON data. Checks size (`.stat().st_size == 0`) to prevent decoding crashes.
  - **`add_task` / `edit_task` / `delete_task` / `mark_completed`**: Implements standard CRUD operations, updating storage upon changes.
- **Lines 143-241 (`TodoCLI`)**: Prints the terminal menu, reads inputs, and formats tables using left-aligned syntax.

## 9. Error Handling
- **Corrupted JSON**: Gracefully defaults to an empty task list if parsing fails.
- **Empty Title Validation**: Throws `ValueError` to prevent blank entries.
- **Invalid ID Entry**: Handles string formats by verifying inputs against `int`.

## 10. Testing Guide
To run the unit tests:
```bash
python -m unittest test_todo.py
```

## 11. Sample Output
```text
=================================================================
                     CURRENT TASKS                     
=================================================================
ID    | Title                | Status     | Description         
-----------------------------------------------------------------
1     | Read Python guide    | ☐ Pending  | Core chapters       
2     | Prepare internship   | ✓ Done     | Resume ready        
=================================================================

--- TO-DO LIST MENU ---
1. View Tasks
2. Add Task
3. Edit Task
4. Delete Task
5. Mark Task Completed
6. Search Tasks
7. Exit
Enter choice (1-7):
```

## 12. Requirements.txt
No external dependencies are required. It utilizes Python standard library modules.

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_2_tasks/
│   └── task_1_todo_list/
│       ├── todo.py
│       ├── test_todo.py
│       └── README.md
```

## 14. Resume Project Description
**Persistent To-Do CLI Application (Codveda Internship)**: Developed a command-line CRUD application using Python 3.12+ with JSON serialization. Created a robust storage controller that checks and handles empty/locked file states, provides task modification capabilities, and features index searches.

## 15. LinkedIn Project Description
📅 Project 4 complete! Created a CLI To-Do List Application in Python utilizing structured JSON storage. Designed with clean MVC principles, data parsing checks, and string search filters. #PythonDev #SoftwareDesign #JSON #CodingSkills

## 16. Viva Interview Questions with Answers
- **Q**: What are the advantages of using JSON over a database like SQLite for this project?
  - **A**: JSON files are human-readable, require no external drivers, and are lightweight for simple projects. However, they are not suitable for multi-user write concurrency.
- **Q**: How do you avoid ID collision when adding new tasks?
  - **A**: By finding the maximum ID currently present in the list and adding 1, or defaulting to 1 if empty.

## 17. Common Mistakes
- Hardcoding the JSON file path, preventing the application from running outside specific directories.
- Crashing when parsing empty JSON storage files.

## 18. Possible Enhancements
- Support for task tags or categories (e.g. Work, Personal, Shopping).
- Integration of deadline dates with alert notifications.
