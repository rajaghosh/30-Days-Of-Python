# Monotonic Stack

## Concept
A monotonic stack is a regular stack with the constraint that elements are always kept in sorted order (either increasing or decreasing). When a new element breaks this order, elements are popped until the order is restored — and the answer for each popped element is recorded at that moment.

**Key insight:** each element is pushed and popped at most once, making the total time O(n).

**Two flavors:**
- **Monotonic Decreasing Stack** (top is smallest) → finds **next greater element**
- **Monotonic Increasing Stack** (top is largest) → finds **next smaller element**

## Core Ideas

| Problem type | Stack order | Pop condition |
|-------------|-------------|---------------|
| Next greater element | Decreasing | `nums[i] > nums[stack[-1]]` |
| Next smaller element | Increasing | `nums[i] < nums[stack[-1]]` |
| Largest rectangle | Increasing indices | `heights[i] < heights[stack[-1]]` |
| Trapping rain water | Decreasing heights | `height[i] > height[stack[-1]]` |

## How to Use the Templates

### Next Greater Element
```python
next_greater([2, 1, 5, 3, 4])
# [5, 5, -1, 4, -1]
```
For each `i`, pop all stack entries where the stacked value < current value. The current value is their "next greater." Push current index.

### Daily Temperatures
```python
daily_temperatures([73,74,75,71,69,72,76,73])
# [1, 1, 4, 2, 1, 1, 0, 0]
```
Same pattern as next greater, but store **days waited** (`i - j`) instead of the value itself.

### Largest Rectangle in Histogram
```python
largest_rectangle_in_histogram([2,1,5,6,2,3])
# 10  (bars 5 and 6, width 2)
```
Maintain an increasing stack of `(start_index, height)`. When a shorter bar is encountered, pop taller bars and compute area: `height × (current_index - start_index)`. Add a sentinel `0` at the end to flush remaining bars.

## Step-by-Step: Solving a Monotonic Stack Problem

1. **What does each element need to know?** — Usually "what is the next greater/smaller element?"
2. **Choose stack order** — decreasing for next-greater; increasing for next-smaller.
3. **Store indices** — almost always store indices, not values, so you can compute distances.
4. **Pop condition** — when `nums[i]` breaks the monotonic order, pop and record.
5. **Sentinel** — append a boundary value (e.g., `0` or `-inf`) to flush remaining stack elements.

## Visualizing Next Greater Element
```
nums = [2, 1, 5, 3, 4]  (decreasing stack — store indices)

i=0: stack=[0]          (val=2)
i=1: stack=[0,1]        (val=1, smaller than 2 → keep)
i=2: val=5 > nums[1]=1 → result[1]=5, pop
          5 > nums[0]=2 → result[0]=5, pop
     stack=[2]          (val=5)
i=3: stack=[2,3]        (val=3, smaller → keep)
i=4: val=4 > nums[3]=3 → result[3]=4, pop
     stack=[2,4]
End: result[2]=-1, result[4]=-1
```

## Common Pitfalls
- Store **indices** in the stack, not values — you need both index (for distance) and value
- Monotonic decreasing finds next-greater; increasing finds next-smaller — easy to mix up
- Histogram: the `start` index for each bar extends back to the last popped bar's start position

## Practice Progression
```
Start here    → Next Greater Element I (LC 496)
Build up      → Daily Temperatures (LC 739)
Intermediate  → Remove K Digits (LC 402)
Challenge     → Largest Rectangle in Histogram (LC 84)
```
