"""
Lecture 023: Quick Sort Algorithm in Python (Part 23)
Module: 03-sorting-algorithms

Problem:
    Sort an array in ascending order using Quick Sort (Divide & Conquer).

Approach:
    1. Partition: Choose `pivot = arr[low]`. Use two pointers `i` (moving right
       while `arr[i] <= pivot`) and `j` (moving left while `arr[j] > pivot`).
       Swap `arr[i]` and `arr[j]` while `i < j`, then swap `arr[low]` with `arr[j]`
       to place the pivot in its final sorted position `j`.
    2. Recurse: Sort `arr[low..p_index - 1]` and `arr[p_index + 1..high]`.

Complexity:
    - Time Complexity: O(N log N) average/best case, O(N^2) worst case (already sorted).
    - Space Complexity: O(log N) average call stack space (O(1) auxiliary array space).
"""


def partition(arr: list[int], low: int, high: int) -> int:
    """Partition `arr[low..high]` around `arr[low]` and return the pivot index."""
    pivot = arr[low]
    i = low
    j = high

    while i < j:
        while i <= high - 1 and arr[i] <= pivot:
            i += 1
        while j >= low + 1 and arr[j] > pivot:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]
    return j


def quick_sort(arr: list[int], low: int, high: int) -> None:
    """Sort `arr[low..high]` in-place using Quick Sort."""
    if low < high:
        p_index = partition(arr, low, high)
        quick_sort(arr, low, p_index - 1)
        quick_sort(arr, p_index + 1, high)


if __name__ == "__main__":
    arr1 = [4, 6, 2, 5, 7, 9, 1, 3]
    quick_sort(arr1, 0, len(arr1) - 1)
    assert arr1 == [1, 2, 3, 4, 5, 6, 7, 9]

    arr2 = [5, 4, 3, 2, 1]
    quick_sort(arr2, 0, len(arr2) - 1)
    assert arr2 == [1, 2, 3, 4, 5]

    arr3 = [1]
    quick_sort(arr3, 0, 0)
    assert arr3 == [1]

    print("All 023_quick_sort tests passed!")
