# Intervals

## Concept
Interval problems deal with ranges `[start, end]` and typically ask you to merge overlapping ranges, count overlaps, or find gaps. The universal first step is **sorting by start time**. After sorting, you only need to compare each interval with the most recently processed one.

**Overlap condition:** intervals `[a, b]` and `[c, d]` overlap if `c <= b` (the new start is before the current end).

## Core Ideas

| Problem type | Sort by | Strategy |
|-------------|---------|----------|
| Merge intervals | Start time | Extend end if overlap |
| Insert interval | — (already sorted) | Find overlap range, merge |
| Min meeting rooms | Start time | Heap of end times |
| Remove min intervals | End time | Greedy: keep earliest-ending |

## How to Use the Templates

### Merge Intervals
```python
merge([[1,3],[2,6],[8,10],[15,18]])
# [[1,6],[8,10],[15,18]]
```
Sort by start. For each interval: if `start <= merged[-1][1]`, extend the last merged interval's end. Otherwise, append as new.

### Insert Interval
```python
insert([[1,3],[6,9]], [2,5])
# [[1,5],[6,9]]
```
Three phases: (1) add all intervals that end before the new one starts, (2) merge all overlapping intervals into the new one, (3) add remaining intervals.

### Meeting Rooms II (Min Rooms)
```python
min_meeting_rooms([[0,30],[5,10],[15,20]])
# 2
```
Sort by start. Maintain a min-heap of end times. For each meeting: if it starts after the earliest-ending room frees up (`heap[0] <= start`), reuse that room (replace in heap). Otherwise, allocate a new room. Heap size = rooms needed.

### Non-overlapping Intervals
```python
erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])
# 1
```
Sort by **end time** (not start). Greedily keep intervals with earliest end. When two intervals overlap, discard the one with the later end.

## Step-by-Step: Solving an Interval Problem

1. **Sort** — by start for merge/insert/meeting rooms; by end for scheduling/removal.
2. **Track the boundary** — either the end of last merged interval, or a heap of end times.
3. **Overlap check** — `new_start <= current_end` means overlap.
4. **Merge** — take `max(current_end, new_end)`.
5. **Edge cases** — empty input, single interval, all intervals overlap.

## Visualizing Merge Intervals
```
Sorted: [1,3], [2,6], [8,10], [15,18]

Start: merged = [[1,3]]

[2,6]: 2 <= 3 → merge → [[1,6]]
[8,10]: 8 > 6 → new   → [[1,6],[8,10]]
[15,18]: 15 > 10 → new → [[1,6],[8,10],[15,18]]
```

## Visualizing Meeting Rooms II
```
Meetings: [0,30],[5,10],[15,20]  (sorted by start)

[0,30]: heap=[] → push 30 → heap=[30]  rooms=1
[5,10]: 5 < heap[0]=30 → new room, push 10 → heap=[10,30]  rooms=2
[15,20]: 15 >= heap[0]=10 → reuse, replace 10 with 20 → heap=[20,30]  rooms=2
```

## Common Pitfalls
- Merge intervals: sort by `x[0]` (start), not `x[1]` (end)
- Non-overlapping: sort by `x[1]` (end) — opposite of merge
- Insert interval: careful about `new_interval` being before/after all existing — handle as edge case

## Practice Progression
```
Start here    → Merge Intervals (LC 56)
Build up      → Insert Interval (LC 57)
Intermediate  → Meeting Rooms II (LC 253)
Challenge     → Non-overlapping Intervals (LC 435)
```
