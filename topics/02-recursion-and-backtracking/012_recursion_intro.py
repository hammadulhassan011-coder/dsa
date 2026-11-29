"""
Lecture 012: Introduction to Recursion Concept
Course: Code & Debug DSA Python Course - Part 12
Date: 2026-11-27

Core Concepts:
1. What is Recursion?
   A function calling itself until a stopping condition is met.
2. Base Condition:
   The terminating condition that stops recursive calls. Without it, recursion continues 
   infinitely until hitting Python's recursion limit (RecursionError: maximum recursion depth exceeded).
3. Call Stack Mechanics:
   - Forward Execution (Pre-recursive call): Code runs before the recursive call as frames are pushed.
   - Stack Unwinding / Backtracking (Post-recursive call): Code runs after recursive call returns as frames pop.

Complexity:
- Time Complexity:  O(N) - N recursive calls made.
- Space Complexity: O(N) - Maximum recursion call stack depth of N frames.
"""

def print_hello_forward(count: int = 0, limit: int = 4):
    """
    Prints 'Hello user' forward (before the recursive call).
    Frames pushed: 0 -> 1 -> 2 -> 3 -> 4 (base condition hit, returns).
    """
    if count == limit:
        return
    print(f"[{count}] Hello user")
    print_hello_forward(count + 1, limit)


def print_hello_backtracking(count: int = 0, limit: int = 4):
    """
    Prints 'Hello Hammad' during stack unwinding (after the recursive call).
    The calls dive to the base case first, and print as the call stack unwinds!
    """
    if count == limit:
        return
    print_hello_backtracking(count + 1, limit)
    print(f"[{count}] Hello Hammad (unwinding)")


if __name__ == "__main__":
    print("=== Forward Execution (Pre-call) ===")
    print_hello_forward(0, 4)
    print("\n=== Stack Unwinding Execution (Post-call) ===")
    print_hello_backtracking(0, 4)
