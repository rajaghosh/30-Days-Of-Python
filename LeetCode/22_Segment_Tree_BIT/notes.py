# ============================================================
# TOPIC: Segment Tree & Binary Indexed Tree (Fenwick Tree)
# ============================================================
# USE WHEN: range sum/min/max queries + point updates
#
# Segment Tree: O(log n) query and update, more flexible
# BIT (Fenwick):  O(log n) prefix sums, simpler code
#
# KEY: BIT uses 1-indexed array and lowbit trick: i & (-i)
# ============================================================

# --- TEMPLATE: Binary Indexed Tree (Fenwick) ---
class BIT:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def update(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)

    def query(self, i):
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & (-i)
        return total

    def range_query(self, l, r):
        return self.query(r) - self.query(l - 1)


# --- TEMPLATE: Segment Tree (range sum) ---
class SegmentTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [0] * (2 * self.n)
        # build
        for i, v in enumerate(nums):
            self.tree[self.n + i] = v
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2*i] + self.tree[2*i+1]

    def update(self, pos, val):
        pos += self.n
        self.tree[pos] = val
        while pos > 1:
            pos //= 2
            self.tree[pos] = self.tree[2*pos] + self.tree[2*pos+1]

    def query(self, l, r):  # [l, r] inclusive
        result = 0
        l += self.n; r += self.n + 1
        while l < r:
            if l & 1:
                result += self.tree[l]; l += 1
            if r & 1:
                r -= 1; result += self.tree[r]
            l >>= 1; r >>= 1
        return result


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Range Sum Query - Mutable (LC 307)
#   - Count of Smaller Numbers After Self (LC 315)
#   - Queue Reconstruction by Height (LC 406)
#
# Hard:
#   - Range Sum Query 2D - Mutable (LC 308)
#   - Reverse Pairs (LC 493)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
