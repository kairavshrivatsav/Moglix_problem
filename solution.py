"""Longest Valid Parentheses solver."""

import sys


def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest valid parentheses substring in O(n) time and O(1) space."""
    if not s:
        return 0

    max_len = 0

    # Left-to-right pass catches valid substrings where '(' never outnumbers ')' at the end.
    left = right = 0
    for ch in s:
        if ch == "(":
            left += 1
        elif ch == ")":
            right += 1
        else:
            raise ValueError(f"Invalid character {ch!r}: expected '(' or ')'.")

        if left == right:
            max_len = max(max_len, 2 * right)
        elif right > left:
            left = right = 0

    # Right-to-left pass catches valid substrings preceded by unmatched '(' characters.
    left = right = 0
    for ch in reversed(s):
        if ch == "(":
            left += 1
        else:
            right += 1

        if left == right:
            max_len = max(max_len, 2 * left)
        elif left > right:
            left = right = 0

    return max_len


def main() -> int:
    """CLI entry point reading input from argument or standard input."""
    if len(sys.argv) > 1:
        s = sys.argv[1]
    else:
        s = sys.stdin.read().strip()

    print(longest_valid_parentheses(s))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
