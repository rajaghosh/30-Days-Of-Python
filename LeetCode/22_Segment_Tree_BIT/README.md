# Segment Tree & Binary Indexed Tree (Fenwick Tree)

## Concept
Both data structures support **range queries** and **point updates** in O(log n), compared to O(n) for a naive array.

- **Segment Tree:** More flexible — supports range sum, min, max, and lazy propagation for range updates.
- **BIT (Fenwick Tree):** Simpler code, smaller constant — supports prefix sum queries and point updates.

**Use case:** problems where you repeatedly update a value and query a range sum/count.

## Core Comparison

| Feature | Segment Tree | BIT (Fenwick) |
|---------|-------------|---------------|
| Point update | O(log n) | O(log n) |
| Range query | O(log n) | O(log n) |
| Range update | O(log n) with lazy | Not straightforward |
| Min/Max query | Yes | No |
| Code complexity | Higher | Lower |

## How to Use the Templates

### BIT (Fenwick Tree)
```python
bit = BIT(n=8)
bit.update(3, 5)       # add 5 at position 3 (1-indexed)
bit.update(5, 2)       # add 2 at position 5
bit.query(5)           # prefix sum [1..5] = 7
bit.range_query(3, 5)  # sum [3..5] = 7
```
**Key trick:** `i += i & (-i)` moves to next responsible node (update). `i -= i & (-i)` moves to parent (query).

### Segment Tree
```python
st = SegmentTree([1, 3, 5, 7, 9, 11])
st.query(1, 3)         # sum of indices 1..3 = 15
st.update(1, 10)       # set index 1 to value 10
st.query(1, 3)         # now = 22
```
Leaf nodes at positions `n..2n-1`. Internal node `i` = sum of children `2i` and `2i+1`.

## Step-by-Step: Solving a Range Query Problem

1. **Identify updates and queries** — what's being updated? What's being queried?
2. **Choose structure** — need min/max? → Segment Tree. Just sums/counts? → BIT.
3. **Use 1-indexed BIT** — BIT requires 1-based indexing; shift input if 0-based.
4. **Range sum = prefix difference** — `range_query(l, r) = query(r) - query(l-1)`.
5. **Count inversions** — classic BIT application: for each element, count how many previous elements are greater.

## Visualizing BIT Update
```
BIT array (1-indexed), n=8:
Position: 1  2  3  4  5  6  7  8
Covers:   1  1-2 3  1-4 5  5-6 7  1-8

update(3, delta):
  tree[3] += delta  → then i = 3 + (3 & -3) = 3+1 = 4
  tree[4] += delta  → then i = 4 + (4 & -4) = 4+4 = 8
  tree[8] += delta  �� then i = 8+8 = 16 > n, stop
```

## Common Pitfalls
- BIT is **1-indexed** — shift all input indices by +1
- Segment Tree `update(pos, val)` in the template **sets** the value, not increments — adjust if needed
- Range queries with BIT: `range_query(l, r) = query(r) - query(l-1)`, not `query(r) - query(l)`

## Practice Progression
```
Start here    → Range Sum Query - Immutable (LC 303)  [just prefix sum]
Build up      → Range Sum Query - Mutable (LC 307)    [needs BIT or Seg Tree]
Intermediate  → Count of Smaller Numbers After Self (LC 315)
Challenge     → Reverse Pairs (LC 493)
```
