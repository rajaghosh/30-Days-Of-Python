# ============================================================
# TOPIC: Monotonic Stack
# ============================================================
# KEY PATTERNS:
#   - Monotonic Increasing Stack: find next smaller element
#   - Monotonic Decreasing Stack: find next greater element
#   - Process left-to-right; pop when invariant breaks
#   - Histogram problems: maintain increasing stack of indices
#
# TIME: O(n) — each element pushed/popped at most once
# ============================================================

# --- TEMPLATE: Next Greater Element ---
def next_greater(nums):
    n = len(nums)
    result = [-1] * n
    stack = []  # indices, decreasing values
    for i in range(n):
        while stack and nums[stack[-1]] < nums[i]:
            result[stack.pop()] = nums[i]
        stack.append(i)
    return result


# --- TEMPLATE: Daily Temperatures ---
def daily_temperatures(temps):
    n = len(temps)
    result = [0] * n
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            result[j] = i - j
        stack.append(i)
    return result


# --- TEMPLATE: Largest Rectangle in Histogram ---
def largest_rectangle_in_histogram(heights):
    stack = []   # increasing stack of indices
    max_area = 0
    heights = heights + [0]   # sentinel to flush remaining
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            max_area = max(max_area, height * (i - idx))
            start = idx
        stack.append((start, h))
    return max_area


# --- TEMPLATE: Trapping Rain Water (Stack approach) ---
def trap_stack(height):
    stack = []
    water = 0
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()
            if not stack:
                break
            width = i - stack[-1] - 1
            bounded_height = min(h, height[stack[-1]]) - height[bottom]
            water += width * bounded_height
        stack.append(i)
    return water


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Daily Temperatures (LC 739)
#   - Next Greater Element I (LC 496)
#   - Remove K Digits (LC 402)
#   - 132 Pattern (LC 456)
#
# Hard:
#   - Largest Rectangle in Histogram (LC 84)
#   - Maximal Rectangle (LC 85)
#   - Trapping Rain Water (LC 42)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
