# Divide and Conquer

## Concept
Divide and conquer splits a problem into smaller subproblems of the same type, solves them independently (often recursively), and combines their results. Unlike DP, subproblems do **not** overlap.

**Three steps:**
1. **Divide** — split problem into subproblems
2. **Conquer** — solve each subproblem recursively
3. **Combine** — merge subproblem results into the final answer

## Complexity Analysis (Master Theorem)
```
T(n) = a·T(n/b) + O(n^d)

a=1, b=2, d=0 → O(log n)   [Binary Search]
a=2, b=2, d=1 → O(n log n) [Merge Sort]
a=2, b=2, d=0 → O(n)       [???]
```

## How to Use the Templates

### Fast Power — Pow(x, n)
```python
my_pow(2.0, 10)    # 1024.0
my_pow(2.0, -2)    # 0.25
```
Split: `x^n = (x²)^(n/2)` if n is even, `x · (x²)^(n/2)` if odd. Halves the exponent each step → O(log n).

### Majority Element
```python
majority_element([2,2,1,1,1,2,2])   # 2
```
Divide in half. If both halves agree → that's the majority. If not, count each candidate in the full range and return the larger.

### Median of Two Sorted Arrays
```python
find_median_sorted_arrays([1,3], [2])   # 2.0
find_median_sorted_arrays([1,2], [3,4]) # 2.5
```
Binary search on the shorter array. Find the correct partition point where all elements on the left are ≤ all elements on the right across both arrays.

## Step-by-Step: Solving a D&C Problem

1. **Identify the divide point** — usually the middle index.
2. **Define the base case** — single element, empty array, etc.
3. **Solve subproblems** — recursive calls on left and right halves.
4. **Combine** — what merging logic produces the full answer?
5. **Verify recurrence** — use substitution or Master Theorem to confirm complexity.

## Visualizing Fast Power
```
pow(2, 10):
  pow(4, 5)
    pow(16, 2)
      pow(256, 1)
        pow(65536, 0) → 1
      256 * 1 = 256  (odd: multiply by base)
    256               (even: no extra multiply)
  4 * 256 = 1024    (odd: multiply by base)
```

## D&C vs DP
```
D&C: subproblems are INDEPENDENT
  → Merge Sort (left and right halves don't share data)
  
DP: subproblems OVERLAP
  → Fibonacci (fib(5) needs fib(4) and fib(3), which share fib(2))
```

## Common Pitfalls
- Median of two arrays: binary search on the **shorter** array — avoids `j < 0` edge cases
- Fast Power: handle `n < 0` by returning `1 / pow(x, -n)`
- Majority Element D&C: counting in `range(lo, hi+1)` is O(n) per merge step, giving O(n log n) total — Boyer-Moore is O(n) but D&C is instructive

## Practice Progression
```
Start here    → Majority Element (LC 169)
Build up      → Pow(x, n) (LC 50)
Intermediate  → Sort an Array (LC 912)  [implement merge sort]
Challenge     → Median of Two Sorted Arrays (LC 4)
```
