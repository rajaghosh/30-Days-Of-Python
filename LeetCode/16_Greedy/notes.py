# ============================================================
# TOPIC: Greedy
# ============================================================
# KEY PATTERNS:
#   - Make locally optimal choice at each step
#   - Sort first, then iterate
#   - Interval scheduling: sort by end time
#   - Jump Game: track max reachable index
#
# PROOF: Usually exchange argument — swapping two adjacent
#        choices never improves the solution
# ============================================================

# --- TEMPLATE: Jump Game ---
def can_jump(nums):
    max_reach = 0
    for i, n in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + n)
    return True


# --- TEMPLATE: Jump Game II (min jumps) ---
def jump(nums):
    jumps = cur_end = cur_far = 0
    for i in range(len(nums) - 1):
        cur_far = max(cur_far, i + nums[i])
        if i == cur_end:
            jumps += 1
            cur_end = cur_far
    return jumps


# --- TEMPLATE: Non-overlapping Intervals ---
def erase_overlap_intervals(intervals):
    intervals.sort(key=lambda x: x[1])  # sort by end
    end = float('-inf')
    removed = 0
    for start, finish in intervals:
        if start >= end:
            end = finish
        else:
            removed += 1
    return removed


# --- TEMPLATE: Partition Labels ---
def partition_labels(s):
    last = {ch: i for i, ch in enumerate(s)}
    result = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            result.append(end - start + 1)
            start = i + 1
    return result


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Assign Cookies (LC 455)
#   - Lemonade Change (LC 860)
#
# Medium:
#   - Jump Game (LC 55)
#   - Jump Game II (LC 45)
#   - Non-overlapping Intervals (LC 435)
#   - Gas Station (LC 134)
#   - Partition Labels (LC 763)
#
# Hard:
#   - Candy (LC 135)
#   - IPO (LC 502)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
