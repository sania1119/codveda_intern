# Task 2: Number Guessing Game

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **Number Guessing Game** is a CLI-based game where the application picks a secret random number between 1 and 100, and the player tries to guess it. The application gives visual feedback (Too High, Too Low, Correct Guess), tracks attempts, displays remaining attempts, and calculates a final score.

## 2. Problem Statement
Many command-line guessing games fail to sanitize non-integer inputs, allow guesses outside bounds (e.g. entering negative numbers or numbers greater than 100), or lack scoring logic. This project provides a structured game loop with boundary validation, score mapping, and restart confirmation.

## 3. Objectives
- Design a CLI game engine using OOP principles.
- Use `random` securely to generate reproducible or fair gaming values.
- Formulate a scoring method based on speed/attempts.
- Handle malformed numeric user interface inputs cleanly.

## 4. Features
- **Dynamic Feedback**: Visual warnings if guesses are "Too High" or "Too Low".
- **Attempts Tracker**: Displays remaining and total attempts.
- **Score System**: Maximum of 100 points, losing 10 points per incorrect guess.
- **Replay Loop**: Prompts user if they wish to start another game round.
- **Validation**: Rejects float inputs, non-numeric strings, and out-of-bounds numbers.

## 5. Technologies Used
- **Language**: Python 3.12+
- **Standard Library Modules**: `random`, `sys`, `typing`, `unittest`

## 6. Folder Structure
```text
task_2_guessing_game/
├── guessing_game.py       # Main application file
├── test_guessing_game.py  # Unit test suite
└── README.md              # Project documentation
```

## 7. Complete Source Code
Can be viewed in [guessing_game.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_1_tasks/task_2_guessing_game/guessing_game.py).

## 8. Line-by-line Explanation
- **Lines 11-14 (`GuessingGame` boundaries)**: `MAX_ATTEMPTS = 10`, `LOWER_BOUND = 1`, and `UPPER_BOUND = 100` are defined as final variables (`Final[int]`) to prevent accidental overwrite.
- **Lines 23-28 (`reset_game`)**: Generates a new random value using `random.randint` and resets tracking counters.
- **Lines 30-45 (`check_guess`)**: Increases `attempts_taken` and decreases `attempts_left`. Returns feedback strings based on mathematical comparison.
- **Lines 47-54 (`calculate_score`)**: Returns 0 if game is lost; otherwise calculates `attempts_left * 10 + 10` so first-try win gives 100, second gives 90, and so on.
- **Lines 57-111 (`GuessingGameCLI`)**: Contains prompt validation loops. Catching `ValueError` handles non-integer entries.

## 9. Error Handling
- **Non-Integer Guess**: Checks that user inputs can be cast to `int` inside a `ValueError` block.
- **Out of Bounds Check**: Ensures `LOWER_BOUND <= guess <= UPPER_BOUND`.
- **KeyboardInterrupt**: Exits gracefully when the user triggers Ctrl+C.

## 10. Testing Guide
To run the unit tests:
```bash
python -m unittest test_guessing_game.py
```

## 11. Sample Output
```text
==================================================
New Game Started! Guess the number between 1 and 100.
You have a maximum of 10 attempts.
==================================================

Remaining attempts: 10
Enter your guess (1-100): 50
Feedback: Too Low

Remaining attempts: 9
Enter your guess (1-100): 75
Feedback: Too High

Remaining attempts: 8
Enter your guess (1-100): 62
🎉 Correct Guess! You found the number 62 in 3 attempts.
Your Score: 80/100
```

## 12. Requirements.txt
No external dependencies are required. It utilizes Python standard library modules.

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_1_tasks/
│   └── task_2_guessing_game/
│       ├── guessing_game.py
│       ├── test_guessing_game.py
│       └── README.md
```

## 14. Resume Project Description
**Number Guessing Game Engine (Codveda Internship)**: Developed an interactive command-line guessing game utilizing Python's `random` package. Integrated type assertions and value boundaries, created a score calculation mechanism, and wrote comprehensive unit tests checking boundary conditions.

## 15. LinkedIn Project Description
🎯 Project 2 completed! Built a CLI Number Guessing Game featuring real-time input boundaries verification and dynamic score evaluations using Python. Clean, modular, and fully tested! #PythonProgramming #SoftwareEngineering #CleanCode #Internship

## 16. Viva Interview Questions with Answers
- **Q**: What happens if the user inputs a decimal number?
  - **A**: The string representation fails to cast to an integer, raising a `ValueError`, which is caught. The CLI warns the user and prompts again.
- **Q**: How is the score calculated?
  - **A**: The formula `score = (remaining_attempts * 10) + 10` rewards faster answers, outputting a value from 0 to 100.

## 17. Common Mistakes
- Hardcoding game boundaries instead of defining them as constants.
- Not resetting the state when the player selects "Play Again".

## 18. Possible Enhancements
- High-score board saving results to a local file.
- Multi-tier difficulty options (Easy, Medium, Hard) that adjust bounds or attempts limit.
