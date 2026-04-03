import unittest

from calculator_engine import evaluate_expression


class TestEvaluateExpression(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(evaluate_expression("1+2"), 3)

    def test_decimal_multiplication(self):
        self.assertEqual(evaluate_expression("3.5*2"), 7.0)

    def test_parentheses(self):
        self.assertEqual(evaluate_expression("(10-4)/3"), 2.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate_expression("5/0")

    def test_invalid_expression(self):
        with self.assertRaises(ValueError):
            evaluate_expression("1++")

    def test_disallow_unsafe_code(self):
        with self.assertRaises(ValueError):
            evaluate_expression("__import__('os').system('dir')")


if __name__ == "__main__":
    unittest.main()
