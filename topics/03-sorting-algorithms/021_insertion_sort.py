"""
Lecture 021: Insertion Sort in Python (Part 21)
Module: 03-sorting-algorithms

Problem:
    Sort an array in ascending order using Insertion Sort.

Approach:
    For each element `key = arr[i]` starting from index `1`:
    - Shift elements in the sorted prefix `arr[0..i-1]` that are greater than `key`
      one position to the right.
    - Insert `key` at `arr[j + 1]`.

Complexity:
    - Time Complexity: O(N^2) worst/average case, O(N) best case (already sorted).
    - Space Complexity: O(1) — in-place sorting.
"""


def insertion_sort(arr: list[int]) -> list[int]:
    """Sort `arr` in-place in ascending order using Insertion Sort."""
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


if __name__ == "__main__":
    assert insertion_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert insertion_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert insertion_sort([3, 1, 4, 1, 5]) == [1, 1, 3, 4, 5]
    assert insertion_sort([]) == []

    print("All 021_insertion_sort tests passed!")
