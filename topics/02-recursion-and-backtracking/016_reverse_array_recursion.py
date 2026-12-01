"""
Lecture 016: Reverse an Array Using Recursion (Part 16)
Module: 02-recursion-and-backtracking

Problem:
    Reverse an array (or a subarray from index `l` to `r`) using recursion.

Approaches:
    1. Out-of-place (11th_day.py):
       Traverse from `index = len(num) - 1` down to `0`, appending each element
       to a new `result` list.
       - Time Complexity: O(N)
       - Space Complexity: O(N) for result list + O(N) recursion call stack

    2. In-place Two-Pointer Swap (11th_day2.py):
       Swap `num[l]` and `num[r]`, then recurse with `(l + 1, r - 1)` until `l >= r`.
       - Time Complexity: O(N) — N/2 swaps
       - Space Complexity: O(N) recursion call stack (O(1) auxiliary array space)
"""


def reverse_array_new(num: list[int], index: int, result: list[int] | None = None) -> list[int]:
    """Return a new reversed list by recursing backwards from `index`."""
    if result is None:
        result = []
    if index < 0:
        return result
    result.append(num[index])
    return reverse_array_new(num, index - 1, result)


def reverse_array_inplace(num: list[int], l: int, r: int) -> list[int]:
    """Reverse `num[l..r]` in place using two-pointer recursion."""
    if l >= r:
        return num
    num[l], num[r] = num[r], num[l]
    return reverse_array_inplace(num, l + 1, r - 1)


if __name__ == "__main__":
    # Approach 1: Out-of-place
    arr1 = [1, 2, 5, 4]
    assert reverse_array_new(arr1, len(arr1) - 1) == [4, 5, 2, 1]
    assert reverse_array_new([], -1) == []

    # Approach 2: In-place subarray reversal (from 11th_day2.py)
    arr2 = [2, 1, 4, 9, 6, 3, 4, 0, 5]
    assert reverse_array_inplace(arr2, 3, 7) == [2, 1, 4, 0, 4, 3, 6, 9, 5]

    # Approach 2: Full array reversal
    arr3 = [1, 2, 3, 4, 5]
    assert reverse_array_inplace(arr3, 0, len(arr3) - 1) == [5, 4, 3, 2, 1]

    print("All 016_reverse_array_recursion tests passed!")
