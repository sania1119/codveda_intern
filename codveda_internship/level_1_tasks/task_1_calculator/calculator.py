"""
Module: calculator.py
Description: A production-quality, PEP 8 compliant command-line calculator.
Supports basic arithmetic operations with strict input validation and error handling.
Python Version: 3.12+
"""

import sys
from typing import NoReturn


class Calculator:
    """
    A class that represents a standard arithmetic calculator.
    Provides methods for basic operations: addition, subtraction, multiplication, and division.
    """

    @staticmethod
    def add(a: float, b: float) -> float:
        """Return the sum of two numbers."""
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        """Return the difference of two numbers."""
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        """Return the product of two numbers."""
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """
        Return the quotient of two numbers.
        Raises:
            ZeroDivisionError: If the divisor is zero.
        """
        if b == 0:
            raise ZeroDivisionError("Error: Division by zero is mathematically undefined.")
        return a / b


class CalculatorCLI:
    """
    Handles CLI interactions, input validation, and user menu flow for the Calculator.
    """

    def __init__(self) -> None:
        self.calculator = Calculator()

    def get_number_input(self, prompt: str) -> float:
        """
        Prompt user for numeric input and validate it.
        Repeats prompt until a valid float is entered.
        """
        while True:
            try:
                user_input = input(prompt).strip()
                # Handle empty input
                if not user_input:
                    print("Input cannot be empty. Please enter a valid number.")
                    continue
                return float(user_input)
            except ValueError:
                print("Invalid input. Please enter a valid numerical value (e.g., 5, 3.14, -10).")

    def display_menu(self) -> None:
        """Display the calculator menu options."""
        print("\n" + "=" * 40)
        print("         CODVEDA SIMPLE CALCULATOR       ")
        print("=" * 40)
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        print("=" * 40)

    def run(self) -> None:
        """Runs the interactive command-line interface loop."""
        while True:
            self.display_menu()
            choice = input("Enter choice (1-5): ").strip()

            if choice == "5":
                print("Exiting Codveda Simple Calculator. Goodbye!")
                break

            if choice not in {"1", "2", "3", "4"}:
                print("Invalid choice! Please select an option between 1 and 5.")
                continue

            # Read inputs
            num1 = self.get_number_input("Enter first number: ")
            num2 = self.get_number_input("Enter second number: ")

            try:
                match choice:
                    case "1":
                        result = self.calculator.add(num1, num2)
                        operation = "+"
                    case "2":
                        result = self.calculator.subtract(num1, num2)
                        operation = "-"
                    case "3":
                        result = self.calculator.multiply(num1, num2)
                        operation = "*"
                    case "4":
                        result = self.calculator.divide(num1, num2)
                        operation = "/"
                    case _:
                        continue

                # Format output nicely (omit trailing .0 if integer)
                formatted_num1 = int(num1) if num1.is_integer() else num1
                formatted_num2 = int(num2) if num2.is_integer() else num2
                formatted_result = int(result) if result.is_integer() else round(result, 6)

                print(f"\nResult: {formatted_num1} {operation} {formatted_num2} = {formatted_result}")

            except ZeroDivisionError as e:
                print(f"\nMath Error: {e}")
            except Exception as e:
                print(f"\nAn unexpected error occurred: {e}")


def main() -> None:
    """Application entry point."""
    try:
        cli = CalculatorCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Exiting calculator.")
        sys.exit(0)


if __name__ == "__main__":
    main()
