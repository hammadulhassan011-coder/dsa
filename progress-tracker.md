# 📅 Daily DSA Progress Tracker

Keep track of your daily study session, lecture numbers, problems solved, and key takeaways.

---

### 🌟 Day 18 — 2026-12-16

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **024** | Arrays | Find the Largest Element in an Array | Easy | ✅ Completed | [`18th_day.py`](./18th_day.py) & [`024_largest_element.py`](./topics/04-arrays-and-matrices/024_largest_element.py) | • **Approach:** Initialize `greater = float("-inf")` and scan once, updating whenever `nums[i] > greater`.<br>• **Time Complexity:** $O(N)$ — single pass.<br>• **Space Complexity:** $O(1)$ — constant extra space. |

---

### 🌟 Day 17 — 2026-12-16

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **023** | Sorting | Quick Sort (Divide & Conquer) | Medium | ✅ Completed | [`17th_day.py`](./17th_day.py) & [`023_quick_sort.py`](./topics/03-sorting-algorithms/023_quick_sort.py) | • **Partition:** Pick `arr[low]` as pivot, move `i` right (`<= pivot`) and `j` left (`> pivot`), swap out-of-order pairs, then place pivot at `j`.<br>• **Time Complexity:** $O(N \log N)$ average/best, $O(N^2)$ worst case.<br>• **Space Complexity:** $O(\log N)$ average call stack ($O(1)$ auxiliary array space).<br>• **Milestone:** Module 03 (Sorting Algorithms) completed! 🎉 |

---

### 🌟 Day 16 — 2026-12-13

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **022** | Sorting | Merge Sort (Divide & Conquer) | Medium | ✅ Completed | [`16th_day.py`](./16th_day.py) & [`022_merge_sort.py`](./topics/03-sorting-algorithms/022_merge_sort.py) | • **Divide:** Split `arr[l..r]` at `mid = (l + r) // 2` and recursively sort both halves.<br>• **Conquer:** Merge two sorted subarrays `left` and `right` back into `arr[l..r]`.<br>• **Time Complexity:** $O(N \log N)$ in all cases.<br>• **Space Complexity:** $O(N)$ — temporary arrays during merge + $O(\log N)$ call stack. |

---

### 🌟 Day 15 — 2026-12-07

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **021** | Sorting | Insertion Sort | Easy | ✅ Completed | [`15th_day.py`](./15th_day.py) & [`021_insertion_sort.py`](./topics/03-sorting-algorithms/021_insertion_sort.py) | • **Approach:** Pick `key = arr[i]` and shift larger elements in `arr[0..i-1]` one position right (`arr[j + 1] = arr[j]`), then insert `key` at `arr[j + 1]`.<br>• **Time Complexity:** $O(N^2)$ worst/average, $O(N)$ best case (already sorted).<br>• **Space Complexity:** $O(1)$ — in-place sorting. |

---

### 🌟 Day 14 — 2026-12-04

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **020** | Sorting | Bubble Sort | Easy | ✅ Completed | [`14th_day.py`](./14th_day.py) & [`020_bubble_sort.py`](./topics/03-sorting-algorithms/020_bubble_sort.py) | • **Approach:** Repeatedly swap adjacent out-of-order elements, bubbling the largest to the end on each pass, with `swapped` flag for early exit.<br>• **Time Complexity:** $O(N^2)$ worst/average, $O(N)$ best case (already sorted).<br>• **Space Complexity:** $O(1)$ — in-place sorting. |

---

### 🌟 Day 13 — 2026-12-02

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **018** | Recursion | Find the Fibonacci Number (Multiple Recursion Calls) | Easy | ✅ Completed | [`13th_day.py`](./13th_day.py) & [`018_fibonacci_number.py`](./topics/02-recursion-and-backtracking/018_fibonacci_number.py) | • **Recurrence:** $F(n) = F(n - 1) + F(n - 2)$ with base case $n \le 1 \rightarrow n$.<br>• **Time Complexity:** $O(2^N)$ — exponential branching.<br>• **Space Complexity:** $O(N)$ — maximum call stack depth. |
| **019** | Sorting | Selection Sort | Easy | ✅ Completed | [`13th_day2.py`](./13th_day2.py) & [`019_selection_sort.py`](./topics/03-sorting-algorithms/019_selection_sort.py) | • **Approach:** Repeatedly find minimum element in unsorted suffix `[i..n-1]` and swap with `arr[i]`.<br>• **Time Complexity:** $O(N^2)$ — nested loops in all cases.<br>• **Space Complexity:** $O(1)$ — in-place sorting. |

---

### 🌟 Day 12 — 2026-12-01

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **017** | Recursion | Check if a String is Palindrome or Not | Easy | ✅ Completed | [`12th_day.py`](./12th_day.py) & [`017_string_palindrome.py`](./topics/02-recursion-and-backtracking/017_string_palindrome.py) | • **Two-Pointer Recursion:** Compare `s[l]` and `s[r]`, recurse on `(l + 1, r - 1)` until `l >= r`.<br>• **Time Complexity:** $O(N)$ — at most $N/2$ comparisons.<br>• **Space Complexity:** $O(N)$ — call stack depth of $N/2$ frames. |

---

### 🌟 Day 11 — 2026-12-01

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **016** | Recursion | Reverse an Array Using Recursion | Easy | ✅ Completed | [`11th_day.py`](./11th_day.py), [`11th_day2.py`](./11th_day2.py), [`016_reverse_array_recursion.py`](./topics/02-recursion-and-backtracking/016_reverse_array_recursion.py) | • **Out-of-place (`11th_day.py`):** Recurse from `index = len(num) - 1` down to `0`, appending to `result` ($O(N)$ Time, $O(N)$ extra space + $O(N)$ call stack).<br>• **In-place Two-Pointer (`11th_day2.py`):** Swap `num[l]` and `num[r]` and recurse with `(l + 1, r - 1)` until `l >= r` ($O(N)$ Time, $O(N)$ call stack, $O(1)$ auxiliary array space). |

---

### 🌟 Day 10 — 2026-11-29

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **015** | Recursion | Factorial of a Number (Functional Recursion) | Easy | ✅ Completed | [`10th_day2.py`](./10th_day2.py) & [`015_factorial.py`](./topics/02-recursion-and-backtracking/015_factorial.py) | • **Recurrence Relation:** $n! = n \times (n - 1)!$ with base cases $0! = 1$ and $1! = 1$.<br>• Computation occurs during return/stack unwinding.<br>• **Time Complexity:** $O(N)$ — $N$ recursive calls.<br>• **Space Complexity:** $O(N)$ — call stack depth of $N$ frames. |

---

### 🌟 Day 9 — 2026-11-29

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **014** | Recursion | Functional vs Parameterized Recursion (Sum 1 to N) | Easy | ✅ Completed | [`9th_day.py`](./9th_day.py), [`10th_day.py`](./10th_day.py), [`014_functional_recursion_sum.py`](./topics/02-recursion-and-backtracking/014_functional_recursion_sum.py) | • **Parameterized (`9th_day.py`):** Passes running sum as parameter `fun(sum + i, i + 1, n)` and prints/returns at base case.<br>• **Functional (`10th_day.py`):** Breaks into subproblem $f(n) = n + f(n - 1)$ with base case $f(1) = 1$. Returns value directly without extra parameters.<br>• **Time & Space Complexity:** $O(N)$ Time, $O(N)$ Call Stack Depth. |

---

### 🌟 Day 8 — 2026-11-28

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **013** | Recursion | Recursion Using Parameters | Easy | ✅ Completed | [`8th_day.py`](./8th_day.py), [`8th_day2.py`](./8th_day2.py), [`013_recursion_parameters.py`](./topics/02-recursion-and-backtracking/013_recursion_parameters.py) | • **Printing X, N times (`8th_day.py`):** Decrement parameter `n` until base case `n == 0`.<br>• **Printing 1 to N (`8th_day2.py`):** Increment parameter `i` until `i > n`.<br>• **Time Complexity:** $O(N)$ — exactly $N$ function calls.<br>• **Space Complexity:** $O(N)$ — auxiliary call stack frames.<br>• *Best Practice:* Passing state via parameters avoids global variables and keeps functions pure. |

---

### 🌟 Day 7 — 2026-11-27

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **012** | Recursion | Introduction to Recursion & Call Stack | Easy | ✅ Completed | [`7th_day.py`](./7th_day.py), [`7th_day2.py`](./7th_day2.py), [`012_recursion_intro.py`](./topics/02-recursion-and-backtracking/012_recursion_intro.py) | • **Base Condition:** Prevents infinite recursion and stack overflow (`RecursionError`).<br>• **Forward Execution (`7th_day.py`):** Code before `greet()` executes while pushing to call stack.<br>• **Stack Unwinding / Backtracking (`7th_day2.py`):** Code after `greet()` executes in reverse order as stack frames pop.<br>• **Time & Space Complexity:** $O(N)$ Time, $O(N)$ Call Stack Depth. |

---

### 🌟 Day 6 — 2026-11-26

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **011** | Basics & Math | Intro to Hashing: Query Frequency Search | Easy | ✅ Completed | [`6th_day.py`](./6th_day.py), [`6th_day1.py`](./6th_day1.py), [`5th_day3.py`](./5th_day3.py), [`011_hashing_intro.py`](./topics/01-basics-and-math/011_hashing_intro.py) | • **Brute Force (Nested Loops - `6th_day.py`):** For every query, scan entire array $\rightarrow O(m \times n)$ Time, $O(1)$ Space. Causes TLE on large arrays.<br>• **Optimal Hash Map (`6th_day1.py`):** Non-nested sequential loops $\rightarrow O(n)$ to build frequency dict + $O(m)$ for queries = **$O(m + n)$ Time**! Uses `hash_map.get(key, 0)` for $O(1)$ safe lookup.<br>• **Space Complexity:** $O(u)$ where $u$ is unique elements in $n$.<br>• **Milestone:** Module 01 (Foundations & Math) completed! 🎉 |

---

### 🌟 Day 5 — 2026-11-25

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **009** | Basics & Math | Print All Factors (Optimal $O(\sqrt{n})$) | Easy | ✅ Completed | [`5th_day.py`](./5th_day.py) & [`009_print_all_factors.py`](./topics/01-basics-and-math/009_print_all_factors.py) | • **Optimal Square-Root:** Iterate $1$ to $\lfloor\sqrt{n}\rfloor$, collecting pair factors $(i, n // i)$.<br>• **Time Complexity:** $O(\sqrt{n}) + O(k \log k)$ for sorting.<br>• **Space Complexity:** $O(k)$ for storing factors.<br>• *Important Boundary:* Loop upper bound must be `int(sqrt(num)) + 1` and check `if i != num // i` so perfect squares (e.g., 36) include 6 without duplicating it. |
| **010** | Basics & Math | Store Frequency in Dictionary (Hashing) | Easy | ✅ Completed | [`5th_day2.py`](./5th_day2.py) & [`010_frequency_distribution.py`](./topics/01-basics-and-math/010_frequency_distribution.py) | • **Hash Map / Dict Counting:** Iterate over list and count occurrences in $O(1)$ average lookup time.<br>• **Time Complexity:** $O(n)$ where $n = \text{len}(list)$.<br>• **Space Complexity:** $O(u)$ where $u$ is number of unique elements.<br>• Pythonic alternatives: `freq.get(x, 0) + 1` or `collections.Counter(arr)`. |

---

### 🌟 Day 4 — 2026-11-24

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **009** | Basics & Math | Print All Factors / Divisors of a Number | Easy | ✅ Completed | [`3rd_day2.py`](./3rd_day2.py), [`4th_day.py`](./4th_day.py), [`009_print_all_factors.py`](./topics/01-basics-and-math/009_print_all_factors.py) | • **Extreme Brute Force:** Iterates `1` to `n`. Time: $O(n)$, Space: $O(k)$.<br>• **Better Approach:** Iterates `1` to `n // 2` then appends `n`. Time: $O(n/2) \approx O(n)$, Space: $O(k)$. Cuts iterations by 50% since no factor other than $n$ exceeds $n/2$. |

---

### 🌟 Day 3 — 2026-11-23

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **008** | Basics & Math | Armstrong Number (LeetCode 1134) | Easy | ✅ Completed | [`3rd_day.py`](./3rd_day.py) & [`008_armstrong_number.py`](./topics/01-basics-and-math/008_armstrong_number.py) | • **Time Complexity:** $O(\log_{10} N)$ — calculating digit count and extraction loop.<br>• **Space Complexity:** $O(1)$ — constant auxiliary memory.<br>• An Armstrong number equals the sum of its digits each raised to power $k$ (number of digits).<br>• Accumulate `total += (ld ** nod)` and compare `total == original_n`. |

---

### 🌟 Day 2 — 2026-11-22

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **007** | Basics & Math | Check Palindrome Number (LeetCode 9) | Easy | ✅ Completed | [`2nd_day.py`](./2nd_day.py) & [`007_palindrome_number.py`](./topics/01-basics-and-math/007_palindrome_number.py) | • **Time Complexity:** $O(\log_{10} N)$ — loop runs for $d = \lfloor\log_{10} N\rfloor + 1$ digits.<br>• **Space Complexity:** $O(1)$ — constant scalar variables.<br>• Reverse number using `result = (result * 10) + (num % 10)` and `num //= 10`.<br>• Compare `result == original_n`. Negative numbers cannot be palindromes. |

---

### 🌟 Day 1 — 2026-11-21

| Lecture # | Module | Problem / Concept | Difficulty | Status | Solution Files | Notes & Key Takeaways |
|:---:|---|---|:---:|:---:|---|---|
| **005** | Basics & Math | Extraction of Digits using Loops | Easy | ✅ Completed | [`1st_day2.py`](./1st_day2.py) & [`005_digit_extraction.py`](./topics/01-basics-and-math/005_digit_extraction.py) | • `n % 10` gives the last digit.<br>• `n // 10` truncates the last digit.<br>• Time Complexity: $O(\log_{10} N)$. |
| **006** | Basics & Math | Count Number of Digits in an Integer | Easy | ✅ Completed | [`1st_day.py`](./1st_day.py), [`1st_day3.py`](./1st_day3.py), [`1st_day4.py`](./1st_day4.py), [`006_count_digits.py`](./topics/01-basics-and-math/006_count_digits.py) | • **Brainstormed approach**: dynamic modulo threshold comparison.<br>• **Standard loop**: `while num > 0: num //= 10` with count accumulator ($O(\log_{10} N)$).<br>• **Optimal $O(1)$ Math**: `int(log10(n) + 1)` using `math.log10`. |

---

### 💡 Daily Practice Checklist
- [x] Brainstorm approach before checking solution
- [x] Analyze Time & Space Complexity
- [x] Implement initial solution and test
- [x] Implement optimized approaches
- [x] Add an entry in this tracker
- [x] Commit & push to GitHub
