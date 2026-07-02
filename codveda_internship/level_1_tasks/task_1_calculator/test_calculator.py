"""
Unit tests for the Calculator class.
Python Version: 3.12+
"""

import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """
    Test suite for checking core Calculator operations.
    """

    def setUp(self) -> None:
        self.calc = Calculator()

    def test_addition_positive_numbers(self) -> None:
        self.assertEqual(self.calc.add(10, 5), 15)

    def test_addition_negative_numbers(self) -> None:
        self.assertEqual(self.calc.add(-10, -5), -15)

    def test_addition_floats(self) -> None:
        self.assertAlmostEqual(self.calc.add(10.5, 5.25), 15.75)

    def test_subtraction(self) -> None:
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(-10, -5), -5)

    def test_multiplication(self) -> None:
        self.assertEqual(self.calc.multiply(10, 5), 50)
        self.assertEqual(self.calc.multiply(10, 0), 0)
        self.assertEqual(self.calc.multiply(-2, 5), -10)

    def test_division(self) -> None:
        self.assertEqual(self.calc.divide(10, 5), 2)
        self.assertAlmostEqual(self.calc.divide(5, 2), 2.5)

    def test_division_by_zero(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)


if __name__ == "__main__":
    unittest.main()
