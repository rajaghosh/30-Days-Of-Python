# ============================================================
# TOPIC: BFS & DFS (General)
# ============================================================
# KEY PATTERNS:
#   - BFS: shortest path, level-by-level, uses deque
#   - DFS: exhaustive search, backtracking, uses stack/recursion
#   - Multi-source BFS: add all sources to queue at once
#   - Bidirectional BFS: meet in the middle (faster for word ladder)
#
# BFS TIME: O(V+E), guarantees shortest path in unweighted graph
# DFS TIME: O(V+E), better for cycle detection, topological sort
# ============================================================

from collections import deque

# --- TEMPLATE: BFS (shortest path, unweighted) ---
def bfs(graph, start, target):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        node, path = queue.popleft()
        if node == target:
            return path
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return []


# --- TEMPLATE: DFS (recursive) ---
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited


# --- TEMPLATE: Multi-source BFS ---
def multi_source_bfs(grid, sources):
    rows, cols = len(grid), len(grid[0])
    dist = [[float('inf')] * cols for _ in range(rows)]
    queue = deque()
    for r, c in sources:
        dist[r][c] = 0
        queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == float('inf'):
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


# --- TEMPLATE: Cycle Detection in Undirected Graph ---
def has_cycle_undirected(graph, n):
    visited = set()
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
    for node in range(n):
        if node not in visited:
            if dfs(node, -1):
                return True
    return False


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Number of Islands (LC 200)
#   - Max Area of Island (LC 695)
#   - Flood Fill (LC 733)
#   - Course Schedule (LC 207) — cycle detection
#   - Word Ladder (LC 127) — BFS shortest
#
# Hard:
#   - Word Ladder II (LC 126)
#   - Shortest Path in Binary Matrix (LC 1091)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
