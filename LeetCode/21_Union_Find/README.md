# Union Find (Disjoint Set Union)

## Concept
Union Find maintains a collection of disjoint sets and supports two operations efficiently:
- **find(x):** which set does `x` belong to? (returns root/representative)
- **union(x, y):** merge the sets containing `x` and `y`

Two optimizations make both operations nearly O(1):
- **Path Compression:** during `find`, flatten all nodes directly to root
- **Union by Rank:** attach smaller tree under larger to keep trees flat

## Core Ideas

| Operation | Time (optimized) | Use case |
|-----------|-----------------|----------|
| `find(x)` | O(α(n)) ≈ O(1) | Which component? |
| `union(x, y)` | O(α(n)) ≈ O(1) | Connect two nodes |
| `connected(x, y)` | O(α(n)) ≈ O(1) | Are they in same component? |

α(n) = inverse Ackermann function — grows so slowly it's practically constant.

## How to Use the Templates

### Initializing
```python
uf = UnionFind(n=5)   # nodes 0..4, each in its own set
```

### Union and Find
```python
uf.union(0, 1)    # merge sets of 0 and 1
uf.union(1, 2)    # merge — now 0, 1, 2 are connected
uf.connected(0, 2)   # True
uf.connected(0, 3)   # False
uf.components         # 3  (sets: {0,1,2}, {3}, {4})
```

### Count Connected Components
```python
count_components(n=5, edges=[[0,1],[1,2],[3,4]])   # 2
```
Create a UF with `n` nodes. Union each edge. Return `uf.components`.

### Detect Cycle (Redundant Connection)
```python
find_redundant_connection([[1,2],[1,3],[2,3]])   # [2,3]
```
Process edges one by one. If `union(u, v)` returns `False` (they're already connected), this edge creates a cycle — it's the redundant one.

## Step-by-Step: Solving a Union Find Problem

1. **Identify the connectivity question** — "are these two things in the same group?"
2. **Define nodes** — what are the elements being grouped? (could be people, cells, strings)
3. **Process edges** — union based on problem conditions.
4. **Query** — use `find` or `connected` to answer questions.
5. **Track component count** — decrement on each successful `union`.

## Visualizing Path Compression
```
Before find(4):
  0 ← 1 ← 2 ← 3 ← 4

After find(4) with path compression:
  0 ← 1
  0 ← 2
  0 ← 3
  0 ← 4

All nodes point directly to root 0. Future finds are O(1).
```

## Union by Rank
```
rank[0] = 2, rank[1] = 1
union(0, 1): attach 1 under 0 (lower rank goes under higher)

     0
    / \
   2   1
```

## Common Pitfalls
- Initialize `parent[i] = i` (each node is its own parent)
- `find` must be called on both nodes before comparing — never compare `parent[x]` directly
- For problems with string labels: map strings to indices first, or use a `dict` as parent

## Practice Progression
```
Start here    → Number of Connected Components (LC 323)
Build up      → Redundant Connection (LC 684)
Intermediate  → Accounts Merge (LC 721)
Challenge     → Redundant Connection II (LC 685)
```
