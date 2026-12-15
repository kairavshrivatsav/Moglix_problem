"""Unit tests for longest_valid_parentheses."""

import unittest

from solution import longest_valid_parentheses


class TestLongestValidParentheses(unittest.TestCase):
    def test_examples(self) -> None:
        self.assertEqual(longest_valid_parentheses("(()"), 2)
        self.assertEqual(longest_valid_parentheses(")()())"), 4)
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_edge_cases(self) -> None:
        self.assertEqual(longest_valid_parentheses("("), 0)
        self.assertEqual(longest_valid_parentheses(")"), 0)
        self.assertEqual(longest_valid_parentheses("()"), 2)
        self.assertEqual(longest_valid_parentheses("()(()"), 2)
        self.assertEqual(longest_valid_parentheses("()(())"), 6)
        self.assertEqual(longest_valid_parentheses("((()))"), 6)
        self.assertEqual(longest_valid_parentheses("))))(((("), 0)
        self.assertEqual(longest_valid_parentheses("(()(((()"), 2)
        self.assertEqual(longest_valid_parentheses("(()())"), 6)

    def test_large_input_constraint(self) -> None:
        n = 30000
        self.assertEqual(longest_valid_parentheses("()" * (n // 2)), n)
        self.assertEqual(longest_valid_parentheses("(" * (n // 2) + ")" * (n // 2)), n)

    def test_invalid_character(self) -> None:
        with self.assertRaises(ValueError):
            longest_valid_parentheses("(a)")


if __name__ == "__main__":
    unittest.main()
