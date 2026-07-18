# Shortest Path Algorithms

## Concept
Shortest path algorithms find the minimum cost route between nodes in a weighted graph. Algorithm choice depends on graph properties:

| Situation | Algorithm | Time |
|-----------|-----------|------|
| Unweighted graph | BFS | O(V+E) |
| Non-negative weights | Dijkstra | O((V+E) log V) |
| Negative weights, no cycle | Bellman-Ford | O(V·E) |
| Negative cycle detection | Bellman-Ford | O(V·E) |
| All-pairs shortest path | Floyd-Warshall | O(V³) |

## How to Use the Templates

### Dijkstra
```python
edges = [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)]
dist = dijkstra(n=4, edges=edges, src=0)
# dist[3] = 4  (0→2→1→3: cost 1+2+1)
```
Use a min-heap of `(distance, node)`. Never process a node with outdated (larger) distance — check `if d > dist[node]: continue`.

### Bellman-Ford
```python
edges = [(0,1,4),(0,2,1),(2,1,-3)]   # negative weight allowed
dist = bellman_ford(n=3, edges=edges, src=0)
# dist[1] = -2  (0→2→1: 1-3)
```
Relax all edges `V-1` times. If any relaxation succeeds on the Vth pass, a negative cycle exists — return `None`.

### Floyd-Warshall
```python
edges = [(0,1,3),(1,2,1),(0,2,7)]
dist = floyd_warshall(n=3, edges=edges)
# dist[0][2] = 4  (0→1→2: 3+1, better than direct 7)
```
Triple loop: `dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])` for all intermediate nodes `k`.

## Step-by-Step: Choosing an Algorithm

```
1. Is the graph unweighted?         → BFS (simpler, faster)
2. Are all weights non-negative?    → Dijkstra
3. Are there negative weights?      → Bellman-Ford
4. Need all-pairs distances?        → Floyd-Warshall
5. Need K-stop constraint?          → Modified Bellman-Ford (limit to K rounds)
```

## Visualizing Dijkstra
```
Graph: 0→1 (4), 0→2 (1), 2→1 (2), 1→3 (1)

Heap: [(0, 0)]
Pop (0,0): dist[0]=0 → push (4,1) and (1,2)
Heap: [(1,2),(4,1)]

Pop (1,2): dist[2]=1 → push (3,1) — better than (4,1)
Heap: [(3,1),(4,1)]

Pop (3,1): dist[1]=3 → push (4,3)
Heap: [(4,1),(4,3)]

Pop (4,1): skip — dist[1]=3 < 4 (stale)
Pop (4,3): dist[3]=4 ✓
```

## Common Pitfalls
- Dijkstra: skip stale heap entries with `if d > dist[node]: continue`
- Bellman-Ford: relax exactly `V-1` times (not `V`) for correct shortest paths
- Floyd-Warshall: initialize `dist[i][i] = 0` and use `float('inf')` for no direct edge
- For LC problems, `n` nodes are often labeled 1..n — adjust indices accordingly

## Practice Progression
```
Start here    → Network Delay Time (LC 743)       [Dijkstra]
Build up      → Cheapest Flights in K Stops (LC 787) [modified Bellman-Ford]
Intermediate  → Path With Minimum Effort (LC 1631)
Challenge     → Find the City With Fewest Neighbors (LC 1334) [Floyd-Warshall]
```
