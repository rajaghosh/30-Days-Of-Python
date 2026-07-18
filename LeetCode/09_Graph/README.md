# Graph

## Concept
A graph is a set of nodes (vertices) connected by edges. It generalises trees by allowing cycles and arbitrary connectivity. Graphs can be:
- **Directed** (edges have direction) or **Undirected**
- **Weighted** (edges have cost) or **Unweighted**
- **Cyclic** or **Acyclic** (DAG)

Most LeetCode graph problems give you an edge list or adjacency matrix and ask about connectivity, shortest path, or cycles.

## Core Ideas

| Problem type | Algorithm | Time |
|-------------|-----------|------|
| Reachability / components | DFS or BFS | O(V+E) |
| Shortest path (unweighted) | BFS | O(V+E) |
| Cycle detection (undirected) | DFS with parent tracking | O(V+E) |
| Cycle detection (directed) | DFS with color (white/gray/black) | O(V+E) |

## How to Use the Templates

### Build Adjacency List
```python
graph = build_graph(n=5, edges=[[0,1],[1,2],[2,3]])
# {0:[1], 1:[0,2], 2:[1,3], 3:[2]}
```
Always build this first. Remove the second `graph[v].append(u)` line for directed graphs.

### DFS (Iterative)
```python
visited = dfs(graph, start=0)
```
Use a stack. Push start, loop: pop → skip if visited → mark visited → push unvisited neighbors.

### BFS (Shortest Path)
```python
distance = bfs_shortest(graph, start=0, end=4)
```
Use a deque. Each element carries `(node, distance)`. Return immediately on reaching the target.

### Connected Components
```python
count = count_components(n=5, edges=[[0,1],[1,2],[3,4]])
# 2
```
Loop over all nodes. For each unvisited node, run DFS to mark the whole component, then increment count.

## Step-by-Step: Solving a Graph Problem

1. **Identify graph type** — directed or undirected? Weighted?
2. **Build adjacency list** — from edge list, matrix, or grid.
3. **Choose traversal** — BFS for shortest path, DFS for reachability/cycles.
4. **Track visited** — use a `set` to avoid revisiting and infinite loops.
5. **Handle disconnected graphs** — loop over all nodes, not just node 0.

## Visualizing BFS Levels
```
Graph: 0—1—2
            |
            3—4

BFS from 0:
Level 0: [0]       distance=0
Level 1: [1]       distance=1
Level 2: [2]       distance=2
Level 3: [3]       distance=3
Level 4: [4]       distance=4
```

## Common Pitfalls
- Not marking a node visited **before** adding it to the BFS queue — causes duplicate processing
- Using recursion for DFS on large graphs — Python's recursion limit is ~1000; use iterative DFS
- Forgetting to handle disconnected graphs — always iterate over all nodes as starting points

## Practice Progression
```
Start here    → Number of Islands (LC 200)
Build up      → Clone Graph (LC 133)
Intermediate  → Pacific Atlantic Water Flow (LC 417)
Challenge     → Word Ladder (LC 127)
```
