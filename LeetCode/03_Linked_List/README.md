# Linked List

## Concept
A linked list is a chain of nodes where each node holds a value and a pointer to the next node. Unlike arrays, there is no index-based access — you must traverse from `head`. The key to linked list problems is careful pointer manipulation without losing references.

## Core Ideas

| Technique | When to use | Time |
|-----------|------------|------|
| Dummy Head | Simplify edge cases (empty list, head changes) | O(1) setup |
| Fast & Slow Pointers | Cycle detection, find middle, kth from end | O(n) |
| Reverse In-Place | Reverse whole list or portion | O(n), O(1) space |
| Merge Two Lists | Combine two sorted lists | O(n+m) |

## How to Use the Templates

### Reverse Linked List
```python
new_head = reverse_list(head)
```
Uses three pointers: `prev=None`, `curr=head`, `nxt`. At each step: save next, point current back, advance both. Draw this out the first time — it's easy to lose track.

### Detect Cycle (Floyd's Algorithm)
```python
if has_cycle(head):
    ...
```
Slow moves 1 step, fast moves 2. If they meet, a cycle exists. If fast reaches `None`, no cycle.

### Find Middle
```python
mid = find_middle(head)
```
When fast reaches end, slow is at the middle. For even-length lists, slow lands at the second middle node.

### Merge Two Sorted Lists
```python
merged_head = merge_two_lists(l1, l2)
```
Use a `dummy` node so you never have to special-case the head. Attach the non-exhausted list at the end.

## Step-by-Step: Solving a Linked List Problem

1. **Draw a small example** — 3–4 nodes, trace pointer changes manually.
2. **Use a dummy head** — prevents special-casing when the head itself changes.
3. **Two-pointer pattern** — most medium problems use fast/slow or two separate pointers.
4. **Don't lose your reference** — always save `curr.next` before changing `curr.next`.
5. **Edge cases** — `None` head, single node, two nodes.

## Visualizing Pointer Reversal
```
Before: prev=None  curr→[1]→[2]→[3]→None

Step 1: nxt = curr.next     → nxt points to [2]
        curr.next = prev    → [1]→None
        prev = curr         → prev points to [1]
        curr = nxt          → curr points to [2]

Step 2: nxt = curr.next     → nxt points to [3]
        curr.next = prev    → [2]→[1]→None
        ...

After:  None←[1]←[2]←[3]   new_head = [3]
```

## Common Pitfalls
- Forgetting to handle `None` before accessing `.next` or `.val`
- Losing the rest of the list by setting `curr.next` too early
- Off-by-one in "remove Nth from end" — use dummy + offset the fast pointer by N+1

## Practice Progression
```
Start here    → Reverse Linked List (LC 206)
Build up      → Linked List Cycle (LC 141)
Intermediate  → Remove Nth Node From End (LC 19)
Challenge     → Merge K Sorted Lists (LC 23)
```
