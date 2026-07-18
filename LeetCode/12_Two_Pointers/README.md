# Two Pointers

## Concept
Two pointers is a pattern where two indices traverse a data structure — usually in opposite directions or at different speeds. It transforms many O(n²) brute-force problems into O(n) solutions by avoiding redundant comparisons.

**Two modes:**
- **Opposite ends:** `lo=0, hi=n-1` moving inward (two-sum, palindrome)
- **Same direction:** `slow` and `fast` moving forward (sliding window, cycle detection)

## Core Ideas

| Pattern | When to use | Time |
|---------|------------|------|
| Opposite ends | Sorted array, target sum | O(n) |
| 3Sum | Fix one, two-pointer on rest | O(n²) |
| Remove duplicates | Write pointer + read pointer | O(n) |
| Partition | Move valid elements to front | O(n) |

## How to Use the Templates

### Two Sum (Sorted Array)
```python
two_sum_sorted([2,7,11,15], target=9)   # [1, 2]  (1-indexed)
```
If sum < target, move `lo` right (need larger). If sum > target, move `hi` left (need smaller). Only works on **sorted** arrays.

### 3Sum
```python
three_sum([-1,0,1,2,-1,-4])   # [[-1,-1,2],[-1,0,1]]
```
Sort first. Fix `nums[i]`, then use two pointers on `nums[i+1:]`. Skip duplicates by advancing past equal values after finding a valid triplet.

### Remove Duplicates In-Place
```python
nums = [1,1,2,3,3]
k = remove_duplicates(nums)   # k=3, nums[:3]=[1,2,3]
```
`write` pointer tracks where the next unique element goes. `read` scans forward; when it finds a new value, copy to `write` position.

### Trapping Rain Water
```python
trap([0,1,0,2,1,0,1,3,2,1,2,1])   # 6
```
Two pointers from both ends. The side with the smaller max height determines the water level at that position. Move the smaller side inward.

## Step-by-Step: Solving a Two-Pointer Problem

1. **Sorted?** — most opposite-ends two-pointer problems require sorted input.
2. **What moves which pointer?** — define the condition that shrinks the search space.
3. **Duplicates** — skip duplicate values after processing to avoid duplicate results.
4. **Fix + two-pointer** — for k-sum (k≥3), fix k-2 elements with nested loops and two-pointer on the remainder.
5. **Edge cases** — array of length < 2, all same elements, no valid answer.

## Visualizing 3Sum
```
nums = [-4,-1,-1,0,1,2]   (after sorting)

Fix i=1 (nums[i]=-1):
  lo=2, hi=5: -1+(-1)+2=0 ✓ → add, skip duplicates
  lo=3, hi=4: -1+0+1=0 ✓ → add

Fix i=2: skip (same as i=1)
Fix i=3 (nums[i]=0):
  lo=4, hi=5: 0+1+2=3 > 0 → hi--
  ...no more valid
```

## Common Pitfalls
- Two Sum on **unsorted** array → use a hash map instead, not two pointers
- 3Sum duplicates: skip both the outer `i` duplicates AND the inner `lo`/`hi` duplicates
- Trapping rain water: the water at position `i` is `min(left_max, right_max) - height[i]`

## Practice Progression
```
Start here    → Valid Palindrome (LC 125)
Build up      → Two Sum II (LC 167)
Intermediate  → 3Sum (LC 15)
Challenge     → Trapping Rain Water (LC 42)
```
