# Sliding Window

## Concept
A sliding window maintains a subset (window) of the array/string and slides it across to find an optimal subarray/substring. Instead of recomputing the entire window at each step, you add the new element entering the window and remove the element leaving it — giving O(n) time.

**Two types:**
- **Fixed size:** window always has exactly `k` elements
- **Variable size:** window expands/shrinks based on a validity condition

## Core Ideas

| Type | Expand | Shrink | Use case |
|------|--------|--------|----------|
| Fixed | right += 1 | remove left when size > k | Max/min of every k elements |
| Variable | right += 1 | left += 1 while invalid | Longest/shortest valid substring |

## How to Use the Templates

### Fixed Window (Max Sum of Size k)
```python
max_sum_subarray([2,1,5,1,3,2], k=3)   # 9  (5+1+3)
```
Initialize with first `k` elements. Slide: add `nums[right]`, subtract `nums[right-k]`.

### Variable Window (Longest Without Repeating)
```python
length_of_longest_substring("abcabcbb")   # 3  ("abc")
```
Expand `hi` rightward. When a repeated character is found inside the window, move `lo` past the previous occurrence.

### Variable Window with Counter (Minimum Window Substring)
```python
min_window_substring("ADOBECODEBANC", "ABC")   # "BANC"
```
Track `have` (characters satisfied) vs `total` (characters needed). Expand until `have == total`, then shrink from the left to minimize the window while still satisfying the condition.

## Step-by-Step: Solving a Sliding Window Problem

1. **Fixed or variable?** — does the problem specify a window size, or ask for longest/shortest?
2. **What defines a valid window?** — write the condition explicitly.
3. **How to update window state?** — use a counter/hashmap for character-based problems.
4. **When to shrink?** — shrink when window becomes invalid (variable) or exceeds size k (fixed).
5. **Track best** — update answer whenever window is valid: `best = max(best, hi - lo + 1)`.

## Visualizing Variable Sliding Window
```
s = "pwwkew",  find longest without repeat

lo=0, hi=0: window="p"       len=1
lo=0, hi=1: window="pw"      len=2
lo=0, hi=2: window="pww" ✗ → move lo past first 'w'
lo=2, hi=2: window="w"       len=1
lo=2, hi=3: window="wk"      len=2
lo=2, hi=4: window="wke"     len=3
lo=2, hi=5: window="wkew" ✗ → move lo past first 'w'
lo=3, hi=5: window="kew"     len=3

Answer: 3
```

## Common Pitfalls
- Variable window: shrink until valid, not just once — use `while` not `if` to shrink
- Minimum window: track the answer only when window is valid (`have == total`)
- Fixed window: don't recompute the sum from scratch each step — add/subtract the boundary elements

## Practice Progression
```
Start here    → Maximum Average Subarray I (LC 643)
Build up      → Longest Substring Without Repeating Characters (LC 3)
Intermediate  → Longest Repeating Character Replacement (LC 424)
Challenge     → Minimum Window Substring (LC 76)
```
