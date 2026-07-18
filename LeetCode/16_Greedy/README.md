# Greedy

## Concept
A greedy algorithm makes the locally optimal choice at each step with the hope that local optima lead to a global optimum. Unlike DP which considers all possibilities, greedy commits to one choice and never revisits it.

**When greedy works:** when a local optimal choice can be proven to never block a better global solution (exchange argument proof).

**When greedy fails:** when local choices interact in complex ways — use DP instead.

## Core Ideas

| Problem type | Greedy choice | Why it works |
|-------------|--------------|--------------|
| Interval scheduling | Pick interval with earliest end | Leaves maximum room for future intervals |
| Jump Game | Track max reachable index | Greedy reach is never worse than any specific path |
| Gas Station | If total gas ≥ total cost, solution exists | Circular property |
| Partition Labels | Extend partition to last occurrence | Character must be contained |

## How to Use the Templates

### Jump Game
```python
can_jump([2,3,1,1,4])   # True
can_jump([3,2,1,0,4])   # False
```
Track `max_reach`. At each index `i`, update `max_reach = max(max_reach, i + nums[i])`. If `i > max_reach` at any point, you're stuck.

### Jump Game II (Minimum Jumps)
```python
jump([2,3,1,1,4])   # 2
```
Track current jump's end (`cur_end`) and farthest reachable (`cur_far`). When you reach `cur_end`, you must jump — increment count, update `cur_end = cur_far`.

### Non-overlapping Intervals
```python
erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])   # 1
```
Sort by **end time**. Greedily keep intervals with earliest end. When two overlap, remove the one with the later end (it blocks more future intervals).

### Partition Labels
```python
partition_labels("ababcbacadefegdehijhklij")
# [9, 7, 8]
```
For each character, record its last occurrence. Walk left to right, extending current partition to `max(end, last[ch])`. Emit a partition when `i == end`.

## Step-by-Step: Solving a Greedy Problem

1. **Sort if needed** — most greedy problems require sorted input (by start, end, value, etc.).
2. **Define the greedy choice** — what local decision do you make at each step?
3. **Verify correctness** — can you swap this choice with another and do better? If no, greedy is valid.
4. **Simulate** — trace a small example to confirm the greedy choice works.
5. **Edge cases** — single element, all elements valid, no valid solution.

## Greedy vs DP Decision
```
Try Greedy first if:
  - Problem involves intervals or scheduling
  - There's a natural "best local choice" (smallest/largest/earliest)
  - The problem says "minimum number of X" or "maximum number of Y"

Fall back to DP if:
  - Each choice affects future choices in complex ways
  - You need to consider multiple sub-cases
```

## Common Pitfalls
- Sorting by wrong key — interval problems: sort by end for max scheduling, by start for merging
- Greedy doesn't always work for 0/1 knapsack (use DP) — but works for fractional knapsack
- Jump Game II: don't increment jump count at the last index — loop `range(len(nums)-1)`

## Practice Progression
```
Start here    → Jump Game (LC 55)
Build up      → Non-overlapping Intervals (LC 435)
Intermediate  → Gas Station (LC 134)
Challenge     → Candy (LC 135)
```
