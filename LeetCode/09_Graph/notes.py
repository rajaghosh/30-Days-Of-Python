# ============================================================
# TOPIC: Graph
# ============================================================
# KEY PATTERNS:
#   - Build adjacency list from edge list
#   - DFS (recursive/iterative) for connected components
#   - BFS for shortest path in unweighted graph
#   - Cycle detection: visited + recursion stack (directed)
#
# TIME: O(V + E)  SPACE: O(V + E)
# ============================================================

from collections import defaultdict, deque

# --- TEMPLATE: Build Adjacency List ---
def build_graph(n, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)  # remove for directed
    return graph


# --- TEMPLATE: DFS (iterative) ---
def dfs(graph, start):
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)
    return visited


# --- TEMPLATE: BFS (shortest path) ---
def bfs_shortest(graph, start, end):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, dist = queue.popleft()
        if node == end:
            return dist
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    return -1


# --- TEMPLATE: Number of Connected Components ---
def count_components(n, edges):
    graph = build_graph(n, edges)
    visited = set()
    count = 0
    for node in range(n):
        if node not in visited:
            dfs_recursive(graph, node, visited)
            count += 1
    return count

def dfs_recursive(graph, node, visited):
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Number of Islands (LC 200)
#   - Clone Graph (LC 133)
#   - Pacific Atlantic Water Flow (LC 417)
#   - Number of Connected Components (LC 323)
#   - Rotting Oranges (LC 994)
#
# Hard:
#   - Word Ladder (LC 127)
#   - Alien Dictionary (LC 269)
#   - Critical Connections in a Network (LC 1192)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
