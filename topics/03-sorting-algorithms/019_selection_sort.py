"""
Lecture 019: Selection Sort in Python (Part 19)
Module: 03-sorting-algorithms

Problem:
    Sort an array in ascending order using Selection Sort.

Approach:
    For each index `i` from `0` to `n - 1`:
    - Find the index `min_index` of the minimum element in `arr[i..n-1]`.
    - Swap `arr[i]` with `arr[min_index]`.

Complexity:
    - Time Complexity: O(N^2) — nested loops (N*(N-1)/2 comparisons) in best, average, and worst cases.
    - Space Complexity: O(1) — in-place sorting.
"""


def selection_sort(arr: list[int]) -> list[int]:
    """Sort `arr` in-place in ascending order using Selection Sort."""
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[min_index] > arr[j]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


if __name__ == "__main__":
    assert selection_sort([3, 4, 1, 5, 7]) == [1, 3, 4, 5, 7]
    assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert selection_sort([]) == []
    assert selection_sort([1]) == [1]

    print("All 019_selection_sort tests passed!")
