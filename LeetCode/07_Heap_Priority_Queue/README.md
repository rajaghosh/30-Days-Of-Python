# Heap / Priority Queue

## Concept
A heap is a complete binary tree that satisfies the heap property: the parent is always smaller (min-heap) or larger (max-heap) than its children. This gives O(1) access to the min/max and O(log n) insertion/deletion.

Python's `heapq` module implements a **min-heap** only. To simulate a max-heap, negate your values.

## Core Ideas

| Pattern | Description | Time |
|---------|-------------|------|
| Top-K smallest | Min-heap of size K, pop when K exceeded | O(n log k) |
| Top-K largest | Max-heap (negate) of size K | O(n log k) |
| K-way merge | Heap with (value, list_index) tuples | O(n log k) |
| Two-heap median | Max-heap (lower half) + Min-heap (upper half) | O(log n) per insert |

## How to Use the Templates

### Kth Largest Element
```python
find_kth_largest([3,2,1,5,6,4], k=2)   # 5
```
Maintain a min-heap of size `k`. The top of the heap is always the kth largest. If a new element beats the top, replace it.

### Top K Frequent
```python
top_k_frequent([1,1,1,2,2,3], k=2)   # [1, 2]
```
Count frequencies, then `heapq.nlargest(k, count, key=count.get)` picks the top-k keys by frequency.

### Merge K Sorted Lists
```python
merge_k_lists(lists)
```
Push the head of each list into the heap. Always pop the minimum, then push that node's next. This merges in O(n log k) where k = number of lists.

## Step-by-Step: Solving a Heap Problem

1. **Identify the "best" element** — are you repeatedly needing the min or max?
2. **Fixed vs dynamic heap** — top-K uses a fixed-size heap; streaming problems use a growing heap.
3. **Two heaps for median** — lower half in max-heap, upper half in min-heap, keep sizes balanced.
4. **Heap with state** — push tuples `(priority, data)` when you need to track more than just the value.
5. **Edge cases** — heap is empty before popping, ties in priority.

## Python Heap Cheatsheet
```python
import heapq

heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappush(heap, 2)

heapq.heappop(heap)          # 1  (smallest)
heap[0]                      # peek without popping

# Max-heap trick (negate values)
heapq.heappush(heap, -5)
-heapq.heappop(heap)         # 5

# Build heap from list in O(n)
nums = [3, 1, 4, 1, 5]
heapq.heapify(nums)

# Efficient replace: pop + push in one step
heapq.heapreplace(heap, new_val)
```

## Common Pitfalls
- Python only has min-heap — always negate for max-heap problems
- Pushing tuples: if first elements are equal, Python compares second elements — ensure they're comparable
- `heapreplace` is faster than `heappop` + `heappush` but only works when heap is non-empty

## Practice Progression
```
Start here    → Last Stone Weight (LC 1046)
Build up      → Kth Largest Element in an Array (LC 215)
Intermediate  → Find Median from Data Stream (LC 295)
Challenge     → Merge K Sorted Lists (LC 23)
```
