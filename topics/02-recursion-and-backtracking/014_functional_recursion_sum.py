"""
Lecture 014: What is Functional Recursion? (Sum of 1 to N Numbers)
Course: Code & Debug DSA Python Course - Part 14
Date: 2026-11-29

Parameterized Recursion vs Functional Recursion:
1. Parameterized Recursion (`9th_day.py`):
   - Passes the accumulated result as a parameter down the recursive calls.
   - Base case prints or returns the accumulated parameter.
   - Example: `fun(sum + i, i + 1, n)`

2. Functional Recursion (`10th_day.py`):
   - The function itself returns the answer directly by breaking into smaller subproblems.
   - Recurrence Relation: f(n) = n + f(n - 1)
   - Base Case: f(0) = 0 (or f(1) = 1)
   - Computation happens on the return journey (stack unwinding).

Complexity Analysis:
- Time Complexity:  O(N) - exactly N function calls.
- Space Complexity: O(N) - N stack frames stored in auxiliary call stack memory.
"""

def sum_parameterized(accumulated_sum: int, i: int, n: int) -> int:
    """
    Computes sum of 1 to n by carrying the accumulator in the parameter.
    """
    if i > n:
        return accumulated_sum
    return sum_parameterized(accumulated_sum + i, i + 1, n)


def sum_functional(n: int) -> int:
    """
    Computes sum of 1 to n using pure functional recursion: f(n) = n + f(n - 1).
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return n + sum_functional(n - 1)


def test_sum_recursion():
    test_values = [1, 5, 10, 50, 100]
    for val in test_values:
        expected = (val * (val + 1)) // 2  # Gauss formula n*(n+1)/2
        param_res = sum_parameterized(0, 1, val)
        func_res = sum_functional(val)

        assert param_res == expected, f"Parameterized failed for {val}: got {param_res}, expected {expected}"
        assert func_res == expected, f"Functional failed for {val}: got {func_res}, expected {expected}"
        print(f"Sum 1 to {val:<3}: {func_res} (Verified with n*(n+1)/2 = {expected})")
    
    print("\nAll test cases passed successfully across both recursive styles!")


if __name__ == "__main__":
    test_sum_recursion()
