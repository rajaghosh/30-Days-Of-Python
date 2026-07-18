# Sorting

## Concept
Sorting arranges elements in a defined order. Knowing the internals of sorting algorithms matters for interviews — not just `list.sort()`. Two algorithms appear most often in problems:
- **Merge Sort:** stable, O(n log n) guaranteed, used to count inversions
- **Quick Select:** O(n) average for finding the kth element without full sort

Python's built-in `sorted()` and `list.sort()` use **Timsort** — a hybrid merge/insertion sort that is O(n log n) worst case and O(n) for nearly sorted data.

## Core Ideas

| Algorithm | Time | Space | Stable | Use case |
|-----------|------|-------|--------|----------|
| Merge Sort | O(n log n) | O(n) | Yes | Count inversions, external sort |
| Quick Sort | O(n log n) avg | O(log n) | No | General purpose |
| Quick Select | O(n) avg | O(1) | — | Kth largest/smallest |
| Counting Sort | O(n+k) | O(k) | Yes | Small integer range |
| Timsort (built-in) | O(n log n) | O(n) | Yes | Everything else |

## How to Use the Templates

### Merge Sort
```python
sorted_arr = merge_sort([5, 2, 8, 1, 9])
# [1, 2, 5, 8, 9]
```
Divide in half, sort each half, merge. The `merge` step is where the sorted order is established.

### Quick Select (Kth Largest)
```python
quick_select([3,2,1,5,6,4], k=2)   # 5
```
Partition into greater/equal/lesser than pivot. Recurse only into the partition containing the kth position. Average O(n), worst O(n²) — use random pivot.

### Custom Sort Key
```python
intervals = [[1,3],[2,6],[8,10]]
intervals.sort(key=lambda x: x[0])   # sort by start time
```
Python's sort key is extremely flexible — use lambdas, `operator.itemgetter`, or custom comparator with `functools.cmp_to_key`.

## Step-by-Step: When to Use Which Sort

```
Need kth element without full sort?  → Quick Select
Need to count inversions?            → Merge Sort
Elements are integers in small range? → Counting Sort
Custom ordering?                     → sorted(arr, key=...)
Everything else?                     → list.sort()  (Timsort)
```

## Merge Step Visualization
```
Left:  [1, 4, 7]
Right: [2, 5, 8]

Compare 1 vs 2 → take 1  →  [1]
Compare 4 vs 2 → take 2  →  [1,2]
Compare 4 vs 5 → take 4  →  [1,2,4]
Compare 7 vs 5 → take 5  →  [1,2,4,5]
Compare 7 vs 8 → take 7  →  [1,2,4,5,7]
Remaining: [8]           →  [1,2,4,5,7,8]
```

## Python Sort Cheatsheet
```python
# Sort in place
nums.sort()
nums.sort(reverse=True)
nums.sort(key=lambda x: -x)          # descending via key

# Return new sorted list
sorted_nums = sorted(nums)
sorted_strs = sorted(words, key=len) # sort by length

# Custom comparator
from functools import cmp_to_key
def compare(a, b): return int(b+a) - int(a+b)  # for largest number
nums.sort(key=cmp_to_key(compare))
```

## Common Pitfalls
- Quick Select: random pivot selection avoids worst-case O(n²) on sorted inputs
- Merge Sort: don't sort in-place naively — merge requires a temporary array
- Counting Sort: only works for non-negative integers in a bounded range

## Practice Progression
```
Start here    → Merge Sorted Array (LC 88)
Build up      → Sort Colors (LC 75)
Intermediate  → Kth Largest Element (LC 215)
Challenge     → Count of Smaller Numbers After Self (LC 315)
```
