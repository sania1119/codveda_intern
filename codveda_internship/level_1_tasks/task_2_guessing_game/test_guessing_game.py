"""
Unit tests for the GuessingGame logic.
Python Version: 3.12+
"""

import unittest
from unittest.mock import patch
from guessing_game import GuessingGame


class TestGuessingGame(unittest.TestCase):
    """
    Test suite for checking GuessingGame core logic and score rules.
    """

    def setUp(self) -> None:
        self.game = GuessingGame()

    @patch("random.randint")
    def test_initial_state(self, mock_randint) -> None:
        mock_randint.return_value = 42
        self.game.reset_game()
        self.assertEqual(self.game.secret_number, 42)
        self.assertEqual(self.game.attempts_left, self.game.MAX_ATTEMPTS)
        self.assertEqual(self.game.attempts_taken, 0)
        self.assertFalse(self.game.is_won)

    def test_check_guess_too_low(self) -> None:
        self.game.secret_number = 50
        result = self.game.check_guess(10)
        self.assertEqual(result, "Too Low")
        self.assertEqual(self.game.attempts_left, self.game.MAX_ATTEMPTS - 1)
        self.assertEqual(self.game.attempts_taken, 1)

    def test_check_guess_too_high(self) -> None:
        self.game.secret_number = 50
        result = self.game.check_guess(90)
        self.assertEqual(result, "Too High")

    def test_check_guess_correct(self) -> None:
        self.game.secret_number = 50
        result = self.game.check_guess(50)
        self.assertEqual(result, "Correct")
        self.assertTrue(self.game.is_won)

    def test_calculate_score_win_first_try(self) -> None:
        self.game.secret_number = 50
        self.game.check_guess(50)
        # 10 attempts max, 1 taken. Attempts left = 9. Score = 9 * 10 + 10 = 100
        self.assertEqual(self.game.calculate_score(), 100)

    def test_calculate_score_win_fifth_try(self) -> None:
        self.game.secret_number = 50
        self.game.check_guess(10)  # try 1
        self.game.check_guess(20)  # try 2
        self.game.check_guess(30)  # try 3
        self.game.check_guess(40)  # try 4
        self.game.check_guess(50)  # try 5 (correct)
        # 10 max, 5 taken. Attempts left = 5. Score = 5 * 10 + 10 = 60
        self.assertEqual(self.game.calculate_score(), 60)

    def test_calculate_score_loss(self) -> None:
        # If the game is not won, score is 0
        self.game.is_won = False
        self.assertEqual(self.game.calculate_score(), 0)


if __name__ == "__main__":
    unittest.main()
