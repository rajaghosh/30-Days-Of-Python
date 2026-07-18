# ============================================================
# TOPIC: Backtracking
# ============================================================
# KEY PATTERNS:
#   - Build solution incrementally, abandon when invalid
#   - Template: choose → explore → unchoose
#   - Use start index to avoid re-using elements
#   - Sort input to prune duplicate branches early
#
# TIME: Exponential (2^n or n!) — prune to reduce constant
# ============================================================

# --- TEMPLATE: Subsets ---
def subsets(nums):
    result = []
    def backtrack(start, path):
        result.append(list(path))
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result


# --- TEMPLATE: Permutations ---
def permutations(nums):
    result = []
    def backtrack(path, remaining):
        if not remaining:
            result.append(list(path))
            return
        for i, n in enumerate(remaining):
            path.append(n)
            backtrack(path, remaining[:i] + remaining[i+1:])
            path.pop()
    backtrack([], nums)
    return result


# --- TEMPLATE: Combination Sum (reuse allowed) ---
def combination_sum(candidates, target):
    result = []
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(list(path))
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])
            path.pop()
    candidates.sort()
    backtrack(0, [], target)
    return result


# --- TEMPLATE: N-Queens ---
def solve_n_queens(n):
    result = []
    cols = set(); diag1 = set(); diag2 = set()

    def backtrack(row, board):
        if row == n:
            result.append(["".join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row-col) in diag1 or (row+col) in diag2:
                continue
            cols.add(col); diag1.add(row-col); diag2.add(row+col)
            board[row][col] = 'Q'
            backtrack(row + 1, board)
            board[row][col] = '.'
            cols.remove(col); diag1.remove(row-col); diag2.remove(row+col)

    board = [['.']*n for _ in range(n)]
    backtrack(0, board)
    return result


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Subsets (LC 78)
#   - Permutations (LC 46)
#   - Combination Sum (LC 39)
#   - Word Search (LC 79)
#   - Palindrome Partitioning (LC 131)
#
# Hard:
#   - N-Queens (LC 51)
#   - Sudoku Solver (LC 37)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
