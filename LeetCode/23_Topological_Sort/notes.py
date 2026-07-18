# ============================================================
# TOPIC: Topological Sort
# ============================================================
# USE WHEN: ordering with dependencies (DAG — directed acyclic graph)
#
# KEY PATTERNS:
#   - Kahn's Algorithm (BFS): track in-degree, process 0-degree nodes
#   - DFS-based: post-order gives reverse topological order
#   - Cycle detection: if not all nodes processed → cycle exists
#
# TIME: O(V + E)  SPACE: O(V + E)
# ============================================================

from collections import deque, defaultdict

# --- TEMPLATE: Kahn's Algorithm (BFS) ---
def topological_sort_bfs(n, prerequisites):
    graph = defaultdict(list)
    in_degree = [0] * n
    for dst, src in prerequisites:
        graph[src].append(dst)
        in_degree[dst] += 1

    queue = deque([i for i in range(n) if in_degree[i] == 0])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == n else []   # [] means cycle


# --- TEMPLATE: DFS-based Topological Sort ---
def topological_sort_dfs(n, prerequisites):
    graph = defaultdict(list)
    for dst, src in prerequisites:
        graph[src].append(dst)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * n
    order = []
    has_cycle = [False]

    def dfs(node):
        if has_cycle[0]: return
        color[node] = GRAY
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                has_cycle[0] = True; return
            if color[neighbor] == WHITE:
                dfs(neighbor)
        color[node] = BLACK
        order.append(node)

    for i in range(n):
        if color[i] == WHITE:
            dfs(i)

    return [] if has_cycle[0] else order[::-1]


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Course Schedule (LC 207) — cycle detection
#   - Course Schedule II (LC 210) — return order
#   - Minimum Height Trees (LC 310)
#   - Parallel Courses (LC 1136)
#
# Hard:
#   - Alien Dictionary (LC 269)
#   - Sequence Reconstruction (LC 444)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
