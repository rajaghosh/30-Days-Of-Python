# ============================================================
# TOPIC: Shortest Path Algorithms
# ============================================================
# ALGORITHM SELECTION:
#   - Unweighted graph      → BFS  O(V+E)
#   - Non-negative weights  → Dijkstra  O((V+E) log V)
#   - Negative weights      → Bellman-Ford  O(VE)
#   - All pairs             → Floyd-Warshall  O(V^3)
#
# ============================================================

import heapq
from collections import defaultdict, deque

# --- TEMPLATE: Dijkstra ---
def dijkstra(n, edges, src):
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))

    dist = [float('inf')] * n
    dist[src] = 0
    heap = [(0, src)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for w, neighbor in graph[node]:
            nd = dist[node] + w
            if nd < dist[neighbor]:
                dist[neighbor] = nd
                heapq.heappush(heap, (nd, neighbor))
    return dist


# --- TEMPLATE: Bellman-Ford ---
def bellman_ford(n, edges, src):
    dist = [float('inf')] * n
    dist[src] = 0
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    # detect negative cycle
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None  # negative cycle exists
    return dist


# --- TEMPLATE: Floyd-Warshall ---
def floyd_warshall(n, edges):
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]
    for i in range(n): dist[i][i] = 0
    for u, v, w in edges:
        dist[u][v] = w
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Network Delay Time (LC 743) — Dijkstra
#   - Cheapest Flights Within K Stops (LC 787) — Bellman-Ford variant
#   - Path With Minimum Effort (LC 1631) — Dijkstra
#
# Hard:
#   - Find the City With the Smallest Number of Neighbors (LC 1334)
#   - Minimum Cost to Reach Destination in Time (LC 1928)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
