# BFS & DFS

## Concept
BFS and DFS are the two fundamental graph traversal strategies.

- **BFS (Breadth-First Search):** Explores all neighbors at distance `d` before moving to distance `d+1`. Guarantees shortest path in unweighted graphs. Uses a **queue**.
- **DFS (Depth-First Search):** Explores as far as possible along each branch before backtracking. Better for exhaustive search, cycle detection, and topological order. Uses a **stack** (or recursion).

## Core Comparison

| Property | BFS | DFS |
|----------|-----|-----|
| Data structure | Queue (deque) | Stack / Recursion |
| Shortest path | Yes (unweighted) | No |
| Memory usage | O(width) — can be large | O(depth) |
| Use for | Shortest path, levels | Cycle detection, backtracking |

## How to Use the Templates

### BFS (Shortest Path)
```python
graph = {0:[1,2], 1:[3], 2:[3], 3:[]}
path = bfs(graph, start=0, target=3)
# [0, 1, 3]  or  [0, 2, 3]  — first shortest found
```
Each queue entry carries `(node, path_so_far)`. Return immediately on reaching target.

### DFS (Recursive)
```python
visited = dfs(graph, node=0)
# {0, 1, 2, 3, ...}
```
Standard recursive DFS. For Python's recursion limit (~1000), use iterative DFS (stack) on large inputs.

### Multi-source BFS
```python
dist = multi_source_bfs(grid, sources=[(0,0),(2,3)])
```
Seed all source nodes into the queue with distance 0 before starting. This finds the distance from the nearest source to every cell in one BFS pass.

### Cycle Detection (Undirected)
```python
has_cycle_undirected(graph, n=4)   # True/False
```
DFS while tracking the parent. If a neighbor is already visited and is NOT the parent, a cycle exists.

## Step-by-Step: Choosing BFS vs DFS

```
Need shortest path?         → BFS
Need all paths/combinations? → DFS + backtracking
Level-by-level processing?  → BFS
Connectivity/components?    → Either (DFS simpler)
Cycle detection?            → DFS
Topological ordering?       → DFS (postorder)
```

## Visualizing BFS vs DFS
```
Graph:     1
          / \
         2   3
        / \
       4   5

BFS order: 1 → 2 → 3 → 4 → 5   (level by level)
DFS order: 1 → 2 → 4 → 5 → 3   (depth first)
```

## Common Pitfalls
- BFS: mark visited **when enqueuing**, not when dequeuing — prevents processing the same node multiple times
- DFS: Python's default recursion limit is 1000 — use `sys.setrecursionlimit()` or iterative DFS for deep graphs
- Multi-source BFS: don't run separate BFS per source — that's O(k × V+E); seed all at once for O(V+E)

## Practice Progression
```
Start here    → Flood Fill (LC 733)
Build up      → Number of Islands (LC 200)
Intermediate  → Rotting Oranges (LC 994)  [multi-source BFS]
Challenge     → Word Ladder (LC 127)      [BFS shortest path]
```
