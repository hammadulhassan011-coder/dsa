"""
Lecture 017: Check if a String is Palindrome or Not (Part 17)
Module: 02-recursion-and-backtracking

Problem:
    Check whether a given string `s` is a palindrome using recursion.

Approach:
    Two-pointer recursion from `l = 0` and `r = len(s) - 1`:
    - Base case: if `l >= r`, all outer pairs matched -> return True.
    - If `s[l] != s[r]` -> return False.
    - Otherwise recurse on `(l + 1, r - 1)`.

Complexity:
    - Time Complexity: O(N) — at most N/2 comparisons.
    - Space Complexity: O(N) — recursion call stack depth of N/2 frames.
"""


def is_palindrome(s: str, l: int = 0, r: int | None = None) -> bool:
    """Return True if string `s` is a palindrome using two-pointer recursion."""
    if r is None:
        r = len(s) - 1
    if l >= r:
        return True
    if s[l] != s[r]:
        return False
    return is_palindrome(s, l + 1, r - 1)


if __name__ == "__main__":
    assert is_palindrome("sas") is True
    assert is_palindrome("madam") is True
    assert is_palindrome("syaas") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True

    print("All 017_string_palindrome tests passed!")
