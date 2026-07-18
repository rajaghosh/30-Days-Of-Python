# ============================================================
# TOPIC: Union Find (Disjoint Set Union)
# ============================================================
# KEY PATTERNS:
#   - find() with path compression
#   - union() by rank to keep tree flat
#   - Use for: connected components, cycle detection,
#              Kruskal's MST, redundant connections
#
# TIME: nearly O(1) per op with path compression + rank
# ============================================================

# --- TEMPLATE: Union Find Class ---
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        self.components -= 1
        return True

    def connected(self, x, y):
        return self.find(x) == self.find(y)


# --- TEMPLATE: Number of Connected Components ---
def count_components(n, edges):
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components


# --- TEMPLATE: Redundant Connection (detect cycle) ---
def find_redundant_connection(edges):
    uf = UnionFind(len(edges) + 1)
    for u, v in edges:
        if not uf.union(u, v):
            return [u, v]
    return []


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Number of Connected Components (LC 323)
#   - Redundant Connection (LC 684)
#   - Accounts Merge (LC 721)
#   - Graph Valid Tree (LC 261)
#
# Hard:
#   - Redundant Connection II (LC 685)
#   - Number of Islands II (LC 305)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
