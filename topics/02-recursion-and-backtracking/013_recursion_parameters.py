"""
Lecture 013: Recursion Using Parameters
Course: Code & Debug DSA Python Course - Part 13
Date: 2026-11-28

Concepts Covered:
1. Printing a value X, N times using a decrementing parameter:
   - Base case: `n == 0`
   - Recursive call: `fun(x, n - 1)`
2. Printing 1 to N linearly using an incrementing parameter:
   - Base case: `i > n`
   - Recursive call: `fun(i + 1, n)`
3. Printing N down to 1 linearly using a decrementing parameter:
   - Base case: `n == 0`
   - Recursive call: `fun(n - 1)`

Complexity Analysis:
- Time Complexity:  O(N) - Loop runs for N recursive steps.
- Space Complexity: O(N) - Auxiliary call stack space for N frames.
"""

def print_x_n_times(x: int, n: int, collector: list = None) -> list:
    """
    Prints/collects value x, n times using decrementing recursion.
    """
    if collector is None:
        collector = []
    if n == 0:
        return collector
    collector.append(x)
    return print_x_n_times(x, n - 1, collector)


def print_1_to_n(i: int, n: int, collector: list = None) -> list:
    """
    Prints/collects numbers from 1 up to n using incrementing recursion.
    """
    if collector is None:
        collector = []
    if i > n:
        return collector
    collector.append(i)
    return print_1_to_n(i + 1, n, collector)


def print_n_to_1(n: int, collector: list = None) -> list:
    """
    Prints/collects numbers from n down to 1.
    """
    if collector is None:
        collector = []
    if n < 1:
        return collector
    collector.append(n)
    return print_n_to_1(n - 1, collector)


def test_parameterized_recursion():
    # 1. Print 3, 4 times
    res1 = print_x_n_times(3, 4)
    assert res1 == [3, 3, 3, 3], f"res1 failed: {res1}"

    # 2. Print 1 to 5
    res2 = print_1_to_n(1, 5)
    assert res2 == [1, 2, 3, 4, 5], f"res2 failed: {res2}"

    # 3. Print 5 to 1
    res3 = print_n_to_1(5)
    assert res3 == [5, 4, 3, 2, 1], f"res3 failed: {res3}"

    print(f"print_x_n_times(3, 4) -> {res1}")
    print(f"print_1_to_n(1, 5)    -> {res2}")
    print(f"print_n_to_1(5)       -> {res3}")
    print("\nAll parameterized recursion test cases passed successfully!")


if __name__ == "__main__":
    test_parameterized_recursion()
