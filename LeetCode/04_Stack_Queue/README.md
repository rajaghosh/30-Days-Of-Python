# Stack & Queue

## Concept
- **Stack (LIFO):** Last In, First Out. Use Python `list` — `append()` to push, `pop()` to pop.
- **Queue (FIFO):** First In, First Out. Use `collections.deque` — `append()` to enqueue, `popleft()` to dequeue. Never use `list.pop(0)` — it's O(n).

Both structures are fundamental building blocks for DFS (stack), BFS (queue), and many parsing problems.

## Core Ideas

| Technique | When to use | Time |
|-----------|------------|------|
| Stack for matching | Balanced parentheses, bracket validation | O(n) |
| Monotonic Stack | Next greater/smaller, histogram area | O(n) |
| Min Stack | Track running minimum alongside values | O(1) per op |
| Queue via two stacks | Amortized O(1) queue from two stacks | O(1) amortized |

## How to Use the Templates

### Valid Parentheses
```python
is_valid("()[]{}")   # True
is_valid("([)]")     # False
```
Push opening brackets. On closing bracket, check if top matches. Return True only if stack is empty at end.

### Min Stack
```python
ms = MinStack()
ms.push(3); ms.push(1); ms.push(5)
ms.get_min()   # 1
ms.pop()
ms.get_min()   # 1  (still correct)
```
Each stack entry stores `(value, current_min)`. No separate tracking needed.

### Queue via Two Stacks
```python
q = MyQueue()
q.push(1); q.push(2)
q.pop()    # 1  (FIFO)
```
`in_stack` receives all pushes. On pop/peek, transfer everything to `out_stack` if it's empty — this reverses the order, giving FIFO behaviour.

## Step-by-Step: Solving a Stack/Queue Problem

1. **Identify the access pattern** — do you need the most recent (stack) or oldest (queue) element?
2. **Monotonic stack?** — if problem asks for "next greater/smaller", think monotonic stack.
3. **Simulate** — trace through a small input step by step with the data structure.
4. **Sentinel/dummy values** — add a `0` or `-inf` to the stack to simplify boundary conditions.
5. **Edge cases** — empty stack before `pop()`, single element.

## Visualizing Monotonic Stack (Next Greater Element)
```
nums = [2, 1, 5, 3, 4]
stack = []   result = [-1, -1, -1, -1, -1]

i=0, num=2 → stack=[0]
i=1, num=1 → stack=[0,1]
i=2, num=5 → pop 1 (1<5): result[1]=5
           → pop 0 (2<5): result[0]=5
           → stack=[2]
i=3, num=3 → stack=[2,3]
i=4, num=4 → pop 3 (3<4): result[3]=4
           → stack=[2,4]
result = [5, 5, -1, 4, -1]
```

## Common Pitfalls
- Using `list.pop(0)` for a queue — it's O(n); use `deque.popleft()` instead
- Not checking `if stack` before `stack[-1]` — causes IndexError
- Monotonic stack direction: increasing stack finds next-smaller, decreasing finds next-greater

## Practice Progression
```
Start here    → Valid Parentheses (LC 20)
Build up      → Min Stack (LC 155)
Intermediate  → Daily Temperatures (LC 739)
Challenge     → Largest Rectangle in Histogram (LC 84)
```
