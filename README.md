# Longest Valid Parentheses

Given a string containing just the characters `'('` and `')'`, return the length of the longest valid (well-formed) parentheses substring.

## Examples

- **Example 1:** `s = "(()"` -> `2` (`"()"`)
- **Example 2:** `s = ")()())"` -> `4` (`"()()"`)
- **Example 3:** `s = ""` -> `0`

## Constraints

- `0 <= s.length <= 3 * 10^4`
- `s[i]` is `'('` or `')'`

## Approach

Uses a two-pass linear scan (`O(n)` time, `O(1)` extra space):
1. Scan left to right counting `'('` and `')'`. Reset when `right > left`, and update the maximum length when `left == right`.
2. Scan right to left counting `'('` and `')'`. Reset when `left > right`, and update the maximum length when `left == right`.

## Usage

Run with a string argument:

```bash
python solution.py ")()())"
```

Run tests:

```bash
python -m unittest discover -v
```
