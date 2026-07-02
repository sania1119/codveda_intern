"""
Module: word_counter.py
Description: A production-quality, PEP 8 compliant Text File Analyzer / Word Counter.
Computes line, character, and word counts, filters out punctuation, and identifies
the most frequent words with complete exception handling.
Python Version: 3.12+
"""

from collections import Counter
from pathlib import Path
import string
import sys
from typing import Dict, List, Tuple


class TextAnalysisResult:
    """
    Data class representing the analysis metrics of a text file.
    """

    def __init__(
        self,
        line_count: int,
        word_count: int,
        char_count: int,
        most_common_words: List[Tuple[str, int]],
    ) -> None:
        self.line_count = line_count
        self.word_count = word_count
        self.char_count = char_count
        self.most_common_words = most_common_words


class WordCounter:
    """
    Handles file opening, parsing, character/word extraction,
    and analysis execution.
    """

    def __init__(self, file_path: str | Path) -> None:
        self.file_path = Path(file_path)

    def analyze(self, top_n: int = 5) -> TextAnalysisResult:
        """
        Reads the file, handles validation, and calculates metrics.
        Raises:
            FileNotFoundError: If the file does not exist.
            IsADirectoryError: If the path points to a directory.
            ValueError: If the file is not a text file or cannot be decoded.
        """
        if not self.file_path.exists():
            raise FileNotFoundError(f"Error: The file '{self.file_path}' does not exist.")

        if self.file_path.is_dir():
            raise IsADirectoryError(f"Error: The path '{self.file_path}' is a directory, not a file.")

        try:
            # Read contents with UTF-8 encoding
            with open(self.file_path, "r", encoding="utf-8") as file:
                content = file.read()
        except UnicodeDecodeError as e:
            raise ValueError("Error: Failed to decode the file. The file is likely a binary or non-UTF8 document.") from e
        except PermissionError as e:
            raise PermissionError(f"Error: Permission denied when accessing '{self.file_path}'.") from e

        # Calculate line count
        # Handle cases where file is empty
        lines = content.splitlines()
        line_count = len(lines)

        # Calculate character count (including spaces/newlines)
        char_count = len(content)

        # Process words: split by whitespace, convert to lower, strip punctuation
        raw_words = content.split()
        cleaned_words: List[str] = []

        # Create translation table to remove punctuation
        translator = str.maketrans("", "", string.punctuation)

        for word in raw_words:
            cleaned = word.translate(translator).lower()
            if cleaned:  # Ignore empty tokens (e.g. isolated punctuation like '-')
                cleaned_words.append(cleaned)

        word_count = len(cleaned_words)

        # Count frequencies
        word_frequencies = Counter(cleaned_words)
        most_common_words = word_frequencies.most_common(top_n)

        return TextAnalysisResult(line_count, word_count, char_count, most_common_words)


class WordCounterCLI:
    """
    Handles terminal user interface inputs, file path checks, and output display.
    """

    @staticmethod
    def display_results(result: TextAnalysisResult, path: Path) -> None:
        """Prints analysis results in a clean formatted layout."""
        print("\n" + "=" * 50)
        print(f"        ANALYSIS RESULTS: {path.name}        ")
        print("=" * 50)
        print(f"Total Lines      : {result.line_count}")
        print(f"Total Words      : {result.word_count}")
        print(f"Total Characters : {result.char_count}")
        print("-" * 50)
        print("Most Common Words (Punctuation Ignored):")
        if result.most_common_words:
            for rank, (word, count) in enumerate(result.most_common_words, 1):
                print(f"  {rank}. '{word}' -> appeared {count} times")
        else:
            print("  No words found in document.")
        print("=" * 50)

    def run(self) -> None:
        """Run the CLI user selection flow."""
        print("=" * 50)
        print("           CODVEDA FILE WORD COUNTER            ")
        print("=" * 50)
        file_input = input("Enter the path to the text file to analyze: ").strip()

        if not file_input:
            print("Error: Input path cannot be empty.")
            return

        path = Path(file_input)
        counter = WordCounter(path)

        try:
            result = counter.analyze()
            self.display_results(result, path)
        except (FileNotFoundError, IsADirectoryError, ValueError, PermissionError) as e:
            print(f"\nAnalysis Failed: {e}")
        except Exception as e:
            print(f"\nAn unexpected system error occurred: {e}")


def main() -> None:
    """Application entry point."""
    try:
        cli = WordCounterCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nProgram interrupted. Exiting Word Counter.")
        sys.exit(0)


if __name__ == "__main__":
    main()
