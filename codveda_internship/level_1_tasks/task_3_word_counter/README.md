# Task 3: Word Counter

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **Word Counter** is a Python command-line file analyzer. It reads plain text files, filters out punctuation, and computes metrics: line count, word count, character count, and identifies the most frequently recurring words in descending order.

## 2. Problem Statement
Many word-counting scripts handle punctuation poorly (e.g. treating "word," and "word" as different elements), fail when parsing files containing special encoding, or crash with non-existent paths. This project delivers a robust text parsing engine that cleans tokens, supports UTF-8 reading, and catches system-level path errors.

## 3. Objectives
- Parse file-based text feeds.
- Implement robust token-cleaning algorithms using `string.punctuation` mapping.
- Calculate occurrences of words using high-performance standard library collections.
- Secure path access against permissions, directories, and binary objects.

## 4. Features
- **Punctuation Stripping**: Ignores punctuation when checking for word repetitions.
- **Case Insensitive**: Normalizes words to lowercase.
- **Top Frequencies Display**: Lists the top 5 most repeated words.
- **Detailed Validation**: Detects if paths are directories, missing, or binary.

## 5. Technologies Used
- **Language**: Python 3.12+
- **Standard Library Modules**: `collections` (`Counter`), `pathlib` (`Path`), `string`, `sys`, `unittest`, `tempfile`

## 6. Folder Structure
```text
task_3_word_counter/
├── word_counter.py        # Main application file
├── test_word_counter.py   # Unit test suite
└── README.md              # Project documentation
```

## 7. Complete Source Code
Can be viewed in [word_counter.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_1_tasks/task_3_word_counter/word_counter.py).

## 8. Line-by-line Explanation
- **Lines 11-26 (`TextAnalysisResult`)**: Data container keeping track of `line_count`, `word_count`, `char_count`, and `most_common_words`.
- **Lines 29-87 (`WordCounter` class)**:
  - **`analyze` (Lines 41-87)**: Validates directory, existence, permission, and Unicode encoding. It uses translation tables (`str.maketrans` and `string.punctuation`) to remove punctuation and strips words before passing them to a `Counter`.
- **Lines 90-134 (`WordCounterCLI` class)**: Triggers execution flow and handles text display.

## 9. Error Handling
- **FileNotFoundError**: Catches missing files.
- **IsADirectoryError**: Prevents trying to open a folder path.
- **UnicodeDecodeError**: Handles binary formats without crashing.
- **PermissionError**: Catches system level read lockouts.

## 10. Testing Guide
To run unit tests:
```bash
python -m unittest test_word_counter.py
```

## 11. Sample Output
```text
==================================================
           CODVEDA FILE WORD COUNTER            
==================================================
Enter the path to the text file to analyze: sample.txt

==================================================
        ANALYSIS RESULTS: sample.txt        
==================================================
Total Lines      : 3
Total Words      : 12
Total Characters : 72
--------------------------------------------------
Most Common Words (Punctuation Ignored):
  1. 'python' -> appeared 3 times
  2. 'learning' -> appeared 2 times
  3. 'is' -> appeared 2 times
  4. 'fun' -> appeared 1 times
  5. 'codveda' -> appeared 1 times
==================================================
```

## 12. Requirements.txt
No external dependencies are required. It utilizes Python standard library modules.

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_1_tasks/
│   └── task_3_word_counter/
│       ├── word_counter.py
│       ├── test_word_counter.py
│       └── README.md
```

## 14. Resume Project Description
**Text File Analyzer & Word Counter (Codveda Internship)**: Built a high-performance CLI text parser utilizing Python 3.12+. Engineered punctuation stripping algorithms using translation tables and `collections.Counter` to track word frequencies. Established verification tests for path checking and binary encoding validation.

## 15. LinkedIn Project Description
📁 Project 3 completed! Constructed an automated text file analyzer in Python. It parses text files, ignores punctuation, and lists top word frequencies with detailed exception handlers. #CleanCode #SoftwareArchitecture #PythonInternship #Coding

## 16. Viva Interview Questions with Answers
- **Q**: What collection did you use to count word frequencies, and why?
  - **A**: `collections.Counter` was used because it is highly optimized, written in C underneath, and offers simple interfaces like `.most_common()`.
- **Q**: How did you filter out punctuation?
  - **A**: By creating a character translation table with `str.maketrans` mapping all elements in `string.punctuation` to `None`.

## 17. Common Mistakes
- Reading files without specifying an encoding (which causes OS-dependent failures).
- Treating trailing punctuation as part of the word (e.g. counting "python." and "python" separately).

## 18. Possible Enhancements
- Integration of a Stop-Word Filter to ignore common connecting words like "the", "and", "is".
- Support for reading from PDF or Word (.docx) documents.
