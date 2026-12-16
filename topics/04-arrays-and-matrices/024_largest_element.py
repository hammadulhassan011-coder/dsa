"""
Lecture 024: Find the Largest Element in an Array (Part 24)
Module: 04-arrays-and-matrices

Problem:
    Find the largest element in a given array of integers.

Approach:
    Initialize `largest = float("-inf")` (or `nums[0]`) and iterate through
    the array, updating `largest` whenever a greater element is found.

Complexity:
    - Time Complexity: O(N) — single pass over the array.
    - Space Complexity: O(1) — constant extra space.
"""


def find_largest(nums: list[int]) -> int | float:
    """Return the largest element in `nums`."""
    largest = float("-inf")
    for num in nums:
        if num > largest:
            largest = num
    return largest


if __name__ == "__main__":
    assert find_largest([-8999, -3, -34, 23, 3]) == 23
    assert find_largest([-10, -5, -1, -20]) == -1
    assert find_largest([42]) == 42

    print("All 024_largest_element tests passed!")
