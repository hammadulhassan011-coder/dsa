"""
Lecture 022: Merge Sort in Python (Part 22)
Module: 03-sorting-algorithms

Problem:
    Sort an array in ascending order using Merge Sort (Divide & Conquer).

Approach:
    1. Divide: Split `arr[l..r]` at `mid = (l + r) // 2` and recursively sort
       `arr[l..mid]` and `arr[mid + 1..r]`.
    2. Conquer (Merge): Merge the two sorted halves `left = arr[l:mid+1]` and
       `right = arr[mid+1:r+1]` back into `arr[l..r]` in sorted order.

Complexity:
    - Time Complexity: O(N log N) in best, average, and worst cases.
    - Space Complexity: O(N) — temporary arrays during merge + O(log N) call stack.
"""


class Solution:
    def mergeSort(self, arr: list[int], l: int, r: int) -> None:
        """Sort `arr[l..r]` in-place using Merge Sort."""
        if l < r:
            mid = (l + r) // 2
            self.mergeSort(arr, l, mid)
            self.mergeSort(arr, mid + 1, r)
            self.merge(arr, l, mid, r)

    def merge(self, arr: list[int], l: int, mid: int, r: int) -> None:
        """Merge two sorted subarrays `arr[l..mid]` and `arr[mid+1..r]`."""
        left = arr[l : mid + 1]
        right = arr[mid + 1 : r + 1]

        i = 0
        j = 0
        k = l

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


if __name__ == "__main__":
    sol = Solution()

    arr1 = [38, 27, 43, 3, 9, 82, 10]
    sol.mergeSort(arr1, 0, len(arr1) - 1)
    assert arr1 == [3, 9, 10, 27, 38, 43, 82]

    arr2 = [5, 4, 3, 2, 1]
    sol.mergeSort(arr2, 0, len(arr2) - 1)
    assert arr2 == [1, 2, 3, 4, 5]

    arr3 = [1]
    sol.mergeSort(arr3, 0, 0)
    assert arr3 == [1]

    print("All 022_merge_sort tests passed!")
