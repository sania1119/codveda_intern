# Task 1: Simple Calculator

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **Simple Calculator** is a robust command-line interface (CLI) application that performs basic arithmetic operations: addition, subtraction, multiplication, and division. It has been built using clean object-oriented principles, detailed validation, and strong safety checks (such as handling division-by-zero or non-numeric inputs).

## 2. Problem Statement
Many CLI calculator applications suffer from poor usability, lack of input validation, crash when encountering non-numeric inputs, or fail abruptly when a division by zero occurs. This project solves these issues by creating a resilient and continuous-execution calculator that remains running until explicitly closed, handles errors gracefully, and conforms to production-level standards.

## 3. Objectives
- Develop a modular CLI calculator.
- Implement isolated operational logic separate from the menu/interaction layers.
- Apply strict input checks to filter out malformed entries.
- Ensure smooth exception handling for math and terminal inputs.

## 4. Features
- **Continuous CLI Menu**: Runs in a loop until option 5 (Exit) is picked.
- **Resilient Input Validation**: Loops prompting the user when alphabetical strings, symbols, or empty spaces are entered.
- **Graceful Error Recovery**: Prevents program crashes on math anomalies (like division by zero).
- **Match Statement Mapping**: Uses Python 3.10+ `match` case pattern matching.

## 5. Technologies Used
- **Language**: Python 3.12+
- **Standard Library Modules**: `sys`, `typing`, `unittest`

## 6. Folder Structure
```text
task_1_calculator/
├── calculator.py          # Main application file
├── test_calculator.py     # Unit test suite
└── README.md              # Project documentation
```

## 7. Complete Source Code
Can be viewed in [calculator.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_1_tasks/task_1_calculator/calculator.py).

## 8. Line-by-line Explanation
- **Lines 10-39 (`Calculator` class)**: Houses the business logic of calculation. `add`, `subtract`, `multiply`, and `divide` are defined as `@staticmethod` because they don't modify class state, allowing clean access.
- **Lines 28-39 (`divide` function)**: Inspects the divisor `b`. If `b == 0`, raises a `ZeroDivisionError` rather than allowing an unhandled overflow.
- **Lines 42-127 (`CalculatorCLI` class)**: Represents the interface controller.
  - **`get_number_input`**: Continuously reads inputs using a `try-except ValueError` construct to convert strings into floats.
  - **`run`**: Contains the loop. It captures user input, maps execution choices via a Python `match` statement, calls the Calculator instance, formats floats cleanly (dropping `.0` decimals where applicable), and catches division or general errors.

## 9. Error Handling
- **Non-Numeric Input**: Handled by catching `ValueError` when calling `float(user_input)`.
- **Division by Zero**: Handled by raising and intercepting `ZeroDivisionError`, keeping the application alive.
- **Interrupts**: Intercepts `KeyboardInterrupt` (Ctrl+C) to exit cleanly without dumping a stack trace.

## 10. Testing Guide
To run the automated test suite:
```bash
python -m unittest test_calculator.py
```

## 11. Sample Output
```text
========================================
         CODVEDA SIMPLE CALCULATOR       
========================================
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit
========================================
Enter choice (1-5): 4
Enter first number: 10
Enter second number: 0

Math Error: Error: Division by zero is mathematically undefined.
```

## 12. Requirements.txt
No external dependencies are required. It utilizes Python standard library modules.

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_1_tasks/
│   └── task_1_calculator/
│       ├── calculator.py
│       ├── test_calculator.py
│       └── README.md
```

## 14. Resume Project Description
**Simple Calculator CLI (Codveda Internship)**: Developed a production-quality CLI arithmetic application using Python 3.12+ incorporating structured exception handling and input sanitization. Automated core operation tests with `unittest` and improved code structure through clean separation of business logic and presentation layers.

## 15. LinkedIn Project Description
🚀 Thrilled to share the first project of my Python Internship at Codveda Technology: a modular CLI Calculator! Created using OOP principles, it handles standard mathematical errors (like division by zero) and invalid text inputs gracefully. #Python #CleanCode #OOP #SoftwareEngineering

## 16. Viva Interview Questions with Answers
- **Q**: Why did you use static methods for operations?
  - **A**: The arithmetic methods do not require access to instance variables or state changes of the class, making `@staticmethod` appropriate, fast, and reusable.
- **Q**: How did you handle user exit?
  - **A**: The loop terminates when the exit menu option is selected, or safely through a `KeyboardInterrupt` handler.

## 17. Common Mistakes
- Not checking for division by zero before performing division.
- Allowing the application to crash when users enter alphabetical characters.

## 18. Possible Enhancements
- Support for multi-operand evaluations (e.g., parsing strings like `2 + 3 * 4`).
- Addition of advanced mathematical operations (logarithmic, trigonometric, power, square root).
