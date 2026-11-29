"""
Lecture 015: Find the Factorial of a Number using Functional Recursion
Course: Code & Debug DSA Python Course - Part 15
Date: 2026-11-29

Recurrence Relation:
- n! = n * (n - 1)!
- Base Cases: 0! = 1, 1! = 1

Execution Flow (for n = 4):
factorial(4)
  -> 4 * factorial(3)
    -> 3 * factorial(2)
      -> 2 * factorial(1)
        -> returns 1 (Base Case)
      -> returns 2 * 1 = 2
    -> returns 3 * 2 = 6
  -> returns 4 * 6 = 24

Complexity Analysis:
- Time Complexity:  O(N) - N recursive multiplications.
- Space Complexity: O(N) - Maximum recursion depth is N call stack frames.
"""

def factorial(n: int) -> int:
    """
    Computes n! using functional recursion.
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def test_factorial():
    test_cases = [
        (0, 1),
        (1, 1),
        (3, 6),
        (4, 24),
        (5, 120),
        (7, 5040)
    ]
    for num, expected in test_cases:
        actual = factorial(num)
        assert actual == expected, f"Failed for {num}: expected {expected}, got {actual}"
        print(f"{num}! = {actual}")
    print("\nAll factorial test cases passed successfully!")


if __name__ == "__main__":
    test_factorial()
