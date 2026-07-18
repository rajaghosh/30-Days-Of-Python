# Binary Search

## Concept
Binary search finds a target in a sorted sequence by halving the search space each step. It runs in O(log n), making it the go-to algorithm whenever the input is sorted or when the answer space is ordered (i.e., if a value `x` works, all values above/below it also work).

**Key insight:** Binary search isn't just for arrays — it applies any time you can answer "is this value feasible?" in O(n) and the feasibility is monotonic (True→True→...→False or False→...→True).

## Core Ideas

| Pattern | Use case | Invariant |
|---------|----------|-----------|
| Classic | Find exact target | `lo <= hi` |
| Left bound | First position ≥ target | `lo < hi`, result = `lo` |
| Right bound | Last position ≤ target | `lo < hi`, result = `hi - 1` |
| Answer space | Binary search on the answer | Check feasibility at each mid |

## How to Use the Templates

### Classic Binary Search
```python
binary_search([1,3,5,7,9], target=5)   # 2 (index)
binary_search([1,3,5,7,9], target=4)   # -1 (not found)
```
`mid = lo + (hi - lo) // 2` — avoids integer overflow (important in other languages, good habit in Python).

### Left Bound (First True)
```python
# Find first index where nums[i] >= target
idx = left_bound(nums, target)
```
The loop condition is `lo < hi` (not `<=`). `hi` narrows to `mid` (not `mid-1`), so it never excludes the answer.

### Search in Rotated Sorted Array
```python
search_rotated([4,5,6,7,0,1,2], target=0)   # 4
```
At least one half is always sorted. Identify which half, then check if target falls in it.

### Binary Search on Answer
```python
min_eating_speed(piles=[3,6,7,11], h=8)   # 4
```
Search space is `[1, max(piles)]`. For each candidate speed `mid`, check feasibility: can Koko finish all piles in `h` hours? If yes, try smaller; if no, try larger.

## Step-by-Step: Solving a Binary Search Problem

1. **Is the input sorted?** → classic binary search.
2. **Is the answer monotonic?** → binary search on answer space.
3. **Define the condition** — what does `feasible(mid)` mean?
4. **Choose lo/hi** — what is the smallest and largest possible answer?
5. **Decide loop termination** — `lo <= hi` for exact match; `lo < hi` for boundary finding.
6. **Return `lo` or `hi`?** — after the loop, `lo == hi` for boundary templates.

## Visualizing Binary Search
```
nums = [1, 3, 5, 7, 9],  target = 7

lo=0, hi=4 → mid=2 → nums[2]=5 < 7 → lo=3
lo=3, hi=4 → mid=3 → nums[3]=7 = 7 → return 3
```

## Common Pitfalls
- `mid = (lo + hi) // 2` — in Python fine, but `lo + (hi-lo)//2` is the safe habit
- Infinite loop: if `lo = mid` (without +1) and condition never moves `hi`, loop runs forever
- Off-by-one: `lo <= hi` for exact search, `lo < hi` for boundary search
- Forgetting to check feasibility at the final `lo` value

## Practice Progression
```
Start here    → Binary Search (LC 704)
Build up      → Search Insert Position (LC 35)
Intermediate  → Search in Rotated Sorted Array (LC 33)
Challenge     → Median of Two Sorted Arrays (LC 4)
```
