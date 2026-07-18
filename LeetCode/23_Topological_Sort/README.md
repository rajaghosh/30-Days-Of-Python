# Topological Sort

## Concept
Topological sort produces a linear ordering of nodes in a **Directed Acyclic Graph (DAG)** such that for every directed edge `u → v`, node `u` comes before `v`. It doesn't exist if the graph has a cycle.

**Real-world uses:** build systems (compile A before B), course prerequisites, task scheduling.

## Two Algorithms

| Algorithm | Approach | Detects cycle? | Returns order? |
|-----------|---------|----------------|----------------|
| Kahn's (BFS) | Process 0-in-degree nodes | Yes (incomplete output) | Yes |
| DFS postorder | Mark finished nodes | Yes (back edge = cycle) | Yes (reversed) |

## How to Use the Templates

### Kahn's Algorithm (BFS)
```python
# n=4 courses, prerequisites=[[1,0],[2,0],[3,1],[3,2]]
order = topological_sort_bfs(n=4, prerequisites=[[1,0],[2,0],[3,1],[3,2]])
# [0, 1, 2, 3]  or  [0, 2, 1, 3]  — valid topological orders
# Returns [] if cycle detected
```
Start by enqueuing all nodes with in-degree 0. Process each node: decrement neighbors' in-degree; if any hits 0, enqueue them. If output length < n, a cycle exists.

### DFS Topological Sort
```python
order = topological_sort_dfs(n=4, prerequisites=[[1,0],[2,0],[3,1],[3,2]])
# Returns [] if cycle detected
```
Three-color DFS: WHITE (unvisited), GRAY (in progress), BLACK (done). Hitting a GRAY node means a back edge → cycle. Append to result in postorder, then reverse.

## Step-by-Step: Solving a Topological Sort Problem

1. **Build the graph** — directed edges from dependency to dependent: `prereq → course`.
2. **Compute in-degrees** — count incoming edges per node (Kahn's only).
3. **Seed the queue** — all nodes with in-degree 0 go in first.
4. **Process** — decrease neighbors' in-degrees; enqueue those that reach 0.
5. **Check completion** — if output size < n, there's a cycle; return empty/False.

## Visualizing Kahn's Algorithm
```
Graph: 0→1, 0→2, 1→3, 2→3

In-degrees: {0:0, 1:1, 2:1, 3:2}
Queue: [0]

Process 0: decrement 1→0, 2→0 → Queue: [1, 2]
Process 1: decrement 3→1    → Queue: [2]
Process 2: decrement 3→0    → Queue: [3]
Process 3: done             → Queue: []

Order: [0, 1, 2, 3]  ✓ (length = n = 4, no cycle)
```

## Course Schedule Pattern
```python
# "Can you finish all courses?" → detect cycle
if topological_sort_bfs(n, prerequisites):
    return True   # valid ordering exists = no cycle

# "Return the order to finish all courses"
return topological_sort_bfs(n, prerequisites)
```

## Common Pitfalls
- Edge direction matters: `[1, 0]` means "to take course 1, first take course 0" → edge is `0 → 1`
- DFS: append to result **after** recursing (postorder), then reverse at the end
- Disconnected nodes: loop over **all** nodes as starting points for DFS; seed **all** 0-in-degree nodes for Kahn's

## Practice Progression
```
Start here    → Course Schedule (LC 207)     [cycle detection]
Build up      → Course Schedule II (LC 210)  [return order]
Intermediate  → Minimum Height Trees (LC 310)
Challenge     → Alien Dictionary (LC 269)
```
