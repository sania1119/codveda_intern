"""
Module: guessing_game.py
Description: A production-quality, PEP 8 compliant CLI Number Guessing Game.
Features robust input validation, score tracking, attempt limits, and play again loops.
Python Version: 3.12+
"""

import random
import sys
from typing import Final


class GuessingGame:
    """
    Encapsulates the rules, state, and scoring logic of the Number Guessing Game.
    """
    MAX_ATTEMPTS: Final[int] = 10
    LOWER_BOUND: Final[int] = 1
    UPPER_BOUND: Final[int] = 100

    def __init__(self) -> None:
        self.secret_number: int = 0
        self.attempts_left: int = 0
        self.attempts_taken: int = 0
        self.is_won: bool = False
        self.reset_game()

    def reset_game(self) -> None:
        """Reset the game state for a new round."""
        self.secret_number = random.randint(self.LOWER_BOUND, self.UPPER_BOUND)
        self.attempts_left = self.MAX_ATTEMPTS
        self.attempts_taken = 0
        self.is_won = False

    def check_guess(self, guess: int) -> str:
        """
        Check the user's guess against the secret number.
        Deducts attempts and updates state.
        Returns:
            str: 'Too High', 'Too Low', or 'Correct'
        """
        self.attempts_taken += 1
        self.attempts_left -= 1

        if guess == self.secret_number:
            self.is_won = True
            return "Correct"
        elif guess > self.secret_number:
            return "Too High"
        else:
            return "Too Low"

    def calculate_score(self) -> int:
        """
        Calculate score based on remaining attempts.
        Returns:
            int: Calculated score (0 - 100)
        """
        if not self.is_won:
            return 0
        # Score calculation formula: remaining attempts * 10
        return self.attempts_left * 10 + 10


class GuessingGameCLI:
    """
    Handles CLI interactions, menu displays, inputs, and validation for the Guessing Game.
    """

    def __init__(self) -> None:
        self.game = GuessingGame()

    def get_valid_guess(self) -> int:
        """
        Prompt the user for a guess and validate it is an integer within bounds.
        """
        prompt = f"Enter your guess ({self.game.LOWER_BOUND}-{self.game.UPPER_BOUND}): "
        while True:
            try:
                user_input = input(prompt).strip()
                if not user_input:
                    print("Input cannot be empty. Please enter a number.")
                    continue
                guess = int(user_input)
                if self.game.LOWER_BOUND <= guess <= self.game.UPPER_BOUND:
                    return guess
                else:
                    print(f"Out of bounds! Enter a number from {self.game.LOWER_BOUND} to {self.game.UPPER_BOUND}.")
            except ValueError:
                print("Invalid input! Please enter a valid whole number.")

    def play_round(self) -> None:
        """Runs a single round of the guessing game."""
        self.game.reset_game()
        print("\n" + "=" * 50)
        print(f"New Game Started! Guess the number between {self.game.LOWER_BOUND} and {self.game.UPPER_BOUND}.")
        print(f"You have a maximum of {self.game.MAX_ATTEMPTS} attempts.")
        print("=" * 50)

        while self.game.attempts_left > 0:
            print(f"\nRemaining attempts: {self.game.attempts_left}")
            guess = self.get_valid_guess()
            result = self.game.check_guess(guess)

            if result == "Correct":
                score = self.game.calculate_score()
                print(f"\n[CORRECT] You found the number {self.game.secret_number} in {self.game.attempts_taken} attempts.")
                print(f"Your Score: {score}/100")
                break
            else:
                print(f"Feedback: {result}")

        else:
            print(f"\n[GAME OVER] You ran out of attempts.")
            print(f"The correct number was: {self.game.secret_number}")

    def run(self) -> None:
        """Runs the application game loop with 'Play Again' verification."""
        try:
            while True:
                self.play_round()
                play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
                if play_again not in ("y", "yes"):
                    print("\nThank you for playing! Exiting Guessing Game.")
                    break
        except KeyboardInterrupt:
            print("\n\nGame terminated. Goodbye!")
            sys.exit(0)


def main() -> None:
    """Application entry point."""
    cli = GuessingGameCLI()
    cli.run()


if __name__ == "__main__":
    main()
