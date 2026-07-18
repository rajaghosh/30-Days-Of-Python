# ============================================================
# TOPIC: Matrix (2D Grid)
# ============================================================
# KEY PATTERNS:
#   - 4-directional DFS/BFS: dr, dc = [(0,1),(0,-1),(1,0),(-1,0)]
#   - Boundary check before accessing cell
#   - In-place visited marking (flip value)
#   - Spiral traversal: shrink boundaries
#
# TIME: O(m*n)  SPACE: O(m*n) for visited or O(1) in-place
# ============================================================

from collections import deque

DIRS = [(0,1),(0,-1),(1,0),(-1,0)]

# --- TEMPLATE: Number of Islands (DFS) ---
def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'   # mark visited in-place
        for dr, dc in DIRS:
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    return count


# --- TEMPLATE: 0/1 Matrix (BFS multi-source) ---
def update_matrix(mat):
    rows, cols = len(mat), len(mat[0])
    dist = [[float('inf')] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] > dist[r][c] + 1:
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


# --- TEMPLATE: Spiral Order ---
def spiral_order(matrix):
    result = []
    top, bottom, left, right = 0, len(matrix)-1, 0, len(matrix[0])-1
    while top <= bottom and left <= right:
        for c in range(left, right+1):   result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom+1):   result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left-1, -1): result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top-1, -1): result.append(matrix[r][left])
            left += 1
    return result


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Number of Islands (LC 200)
#   - Rotting Oranges (LC 994)
#   - Spiral Matrix (LC 54)
#   - Set Matrix Zeroes (LC 73)
#   - 01 Matrix (LC 542)
#
# Hard:
#   - Maximal Rectangle (LC 85)
#   - Word Search (LC 79)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
