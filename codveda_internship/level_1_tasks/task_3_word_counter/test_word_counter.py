"""
Unit tests for WordCounter logic.
Python Version: 3.12+
"""

import tempfile
import unittest
from pathlib import Path
from word_counter import WordCounter


class TestWordCounter(unittest.TestCase):
    """
    Test suite for Text File Analyzer and Word Counter.
    """

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.temp_dir_path = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_analyze_standard_text(self) -> None:
        file_path = self.temp_dir_path / "sample.txt"
        content = "Hello world! Hello Python. Hello Codveda, hello."
        file_path.write_text(content, encoding="utf-8")

        counter = WordCounter(file_path)
        result = counter.analyze(top_n=3)

        # Expected counts:
        # Lines: 1
        # Chars: len(content) -> 48
        # Words: [hello, world, hello, python, hello, codveda, hello] -> 7 words
        # Cleaned words frequencies: hello (4), world (1), python (1), codveda (1)
        self.assertEqual(result.line_count, 1)
        self.assertEqual(result.char_count, 48)
        self.assertEqual(result.word_count, 7)
        self.assertEqual(result.most_common_words[0], ("hello", 4))

    def test_analyze_empty_file(self) -> None:
        file_path = self.temp_dir_path / "empty.txt"
        file_path.write_text("", encoding="utf-8")

        counter = WordCounter(file_path)
        result = counter.analyze()

        self.assertEqual(result.line_count, 0)
        self.assertEqual(result.char_count, 0)
        self.assertEqual(result.word_count, 0)
        self.assertEqual(len(result.most_common_words), 0)

    def test_file_not_found(self) -> None:
        counter = WordCounter(self.temp_dir_path / "non_existent.txt")
        with self.assertRaises(FileNotFoundError):
            counter.analyze()

    def test_is_directory_error(self) -> None:
        counter = WordCounter(self.temp_dir_path)
        with self.assertRaises(IsADirectoryError):
            counter.analyze()

    def test_binary_file_handling(self) -> None:
        # Write dummy binary data that cannot be parsed as UTF-8 easily
        file_path = self.temp_dir_path / "binary.bin"
        with open(file_path, "wb") as f:
            f.write(b"\x80\x81\xff\x00\x01\x02")

        counter = WordCounter(file_path)
        with self.assertRaises(ValueError):
            counter.analyze()


if __name__ == "__main__":
    unittest.main()
