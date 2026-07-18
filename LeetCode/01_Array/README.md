# Array

## Concept
An array is a contiguous block of memory storing elements of the same type. In Python, `list` serves as a dynamic array. Most LeetCode array problems involve scanning, transforming, or querying subarrays efficiently.

## Core Ideas

| Technique | When to use | Time |
|-----------|------------|------|
| Prefix Sum | Range sum queries without recomputing | O(n) build, O(1) query |
| Kadane's Algorithm | Maximum sum contiguous subarray | O(n) |
| Dutch National Flag | In-place 3-way partition | O(n) |
| Buy/Sell Stock | Single pass, track min seen so far | O(n) |

## How to Use the Templates

### Prefix Sum
```python
prefix = prefix_sum(nums)
# sum of nums[l..r] = prefix[r+1] - prefix[l]
range_sum = prefix[r + 1] - prefix[l]
```
Use this whenever a problem asks for sum of a subrange multiple times.

### Kadane's Algorithm
```python
result = max_subarray(nums)
```
Tracks `cur_sum` (best sum ending here) and `max_sum` (global best). Reset `cur_sum` to `n` when adding it would make it worse.

### Dutch National Flag
```python
sort_colors(nums)  # modifies in-place
```
Three-pointer approach: `lo` (boundary of 0s), `mid` (current), `hi` (boundary of 2s). Swap based on `nums[mid]`.

## Step-by-Step: Solving an Array Problem

1. **Read constraints** — what is `n`? What values are allowed?
2. **Brute force first** — nested loops O(n²) to verify correctness.
3. **Optimize** — can prefix sum eliminate inner loop? Can sorting help?
4. **Two passes or one?** — many problems need only one left-to-right pass.
5. **Edge cases** — empty array, single element, all same values.

## Common Pitfalls
- Off-by-one in prefix sum indexing (use size `n+1`)
- Modifying array while iterating — use a copy or two pointers
- Integer overflow in sum — Python handles this natively

## Practice Progression
```
Start here    → Two Sum (LC 1)
Build up      → Maximum Subarray (LC 53)
Intermediate  → Product of Array Except Self (LC 238)
Challenge     → Trapping Rain Water (LC 42)
```
