# Matrix (2D Grid)

## Concept
A matrix is a 2D array accessed by `(row, col)`. Most matrix problems are graph problems in disguise — cells are nodes and adjacency is defined by 4-directional (or 8-directional) neighbors. The main challenge is boundary checking and visited tracking.

## Core Ideas

| Technique | When to use | Time |
|-----------|------------|------|
| 4-directional DFS | Flood fill, connected regions | O(m×n) |
| BFS (multi-source) | Shortest distance from multiple origins | O(m×n) |
| In-place visited marking | Mark with sentinel value to avoid extra space | O(1) space |
| Spiral traversal | Shrink boundaries inward | O(m×n) |

## How to Use the Templates

### Number of Islands (DFS)
```python
grid = [["1","1","0"],["1","0","0"],["0","0","1"]]
num_islands(grid)   # 2
```
For each unvisited `'1'`, run DFS and flip connected `'1'`s to `'0'` (visited marker). Each DFS call = one island.

### 0/1 Matrix (Multi-source BFS)
```python
mat = [[0,0,0],[0,1,0],[1,1,1]]
update_matrix(mat)
# [[0,0,0],[0,1,0],[1,2,1]]
```
Start BFS from **all** `0` cells simultaneously. Each `1` cell gets the distance of the nearest `0`. This is more efficient than running BFS from each `1` separately.

### Spiral Order
```python
spiral_order([[1,2,3],[4,5,6],[7,8,9]])
# [1,2,3,6,9,8,7,4,5]
```
Maintain four boundaries (`top`, `bottom`, `left`, `right`). Traverse the perimeter, shrink inward, repeat.

## Step-by-Step: Solving a Matrix Problem

1. **Define neighbors** — 4-directional for most problems, 8-directional for diagonal movement.
2. **Boundary check** — always validate `0 <= r < rows` and `0 <= c < cols` before accessing.
3. **Visited strategy** — separate `visited` set, or flip the cell value in-place.
4. **BFS vs DFS** — BFS for shortest distance, DFS for exhaustive region exploration.
5. **Multi-source BFS** — if you need distance from multiple origins, seed all sources at once.

## The 4-Direction Template
```python
DIRS = [(0,1),(0,-1),(1,0),(-1,0)]  # right, left, down, up

def in_bounds(r, c, rows, cols):
    return 0 <= r < rows and 0 <= c < cols

for dr, dc in DIRS:
    nr, nc = r + dr, c + dc
    if in_bounds(nr, nc, rows, cols):
        # process neighbor
```

## Visualizing Multi-Source BFS (0/1 Matrix)
```
Initial:          After BFS:
0  0  0           0  0  0
0  1  0    →      0  1  0
1  1  1           1  2  1

All 0s are distance 0. Each 1 gets distance = nearest 0.
```

## Common Pitfalls
- Forgetting to restore in-place markers if the grid must remain unchanged after the call
- 8-directional vs 4-directional — read the problem carefully
- Multi-source BFS: add all sources to the queue **before** starting — not one at a time

## Practice Progression
```
Start here    → Flood Fill (LC 733)
Build up      → Number of Islands (LC 200)
Intermediate  → Rotting Oranges (LC 994)
Challenge     → Word Search (LC 79)
```
