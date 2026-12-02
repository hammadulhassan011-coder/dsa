"""
Lecture 018: Find the Fibonacci Number (Part 18)
Module: 02-recursion-and-backtracking

Problem:
    Find the Nth Fibonacci number using recursion.
    F(0) = 0, F(1) = 1, F(n) = F(n - 1) + F(n - 2) for n >= 2.

Approach:
    Multiple recursion calls:
    - Base case: if `n <= 1`, return `n`.
    - Recursive case: return `fib(n - 1) + fib(n - 2)`.

Complexity:
    - Time Complexity: O(2^N) — each call branches into two recursive calls.
    - Space Complexity: O(N) — maximum call stack depth is N.
"""


class Solution:
    def fib(self, n: int) -> int:
        """Return the Nth Fibonacci number using recursion."""
        if n <= 1:
            return n
        return self.fib(n - 1) + self.fib(n - 2)


if __name__ == "__main__":
    sol = Solution()
    assert sol.fib(0) == 0
    assert sol.fib(1) == 1
    assert sol.fib(4) == 3
    assert sol.fib(6) == 8

    print("All 018_fibonacci_number tests passed!")
