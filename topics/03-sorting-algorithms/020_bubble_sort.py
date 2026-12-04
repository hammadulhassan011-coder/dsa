"""
Lecture 020: Bubble Sort in Python (Part 20)
Module: 03-sorting-algorithms

Problem:
    Sort an array in ascending order using Bubble Sort with early-exit optimization.

Approach:
    For each pass `i` from `0` to `n - 1`:
    - Compare adjacent elements `arr[j]` and `arr[j + 1]` for `j` in `0..n-2-i`.
    - Swap if `arr[j] > arr[j + 1]` and mark `swapped = True`.
    - If no swaps occurred during the pass, the array is already sorted -> break early.

Complexity:
    - Time Complexity: O(N^2) worst/average case, O(N) best case (already sorted).
    - Space Complexity: O(1) — in-place sorting.
"""


def bubble_sort(arr: list[int]) -> list[int]:
    """Sort `arr` in-place in ascending order using Bubble Sort."""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    assert bubble_sort([3, 7, 2, 5, 4]) == [2, 3, 4, 5, 7]
    assert bubble_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert bubble_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert bubble_sort([]) == []

    print("All 020_bubble_sort tests passed!")
