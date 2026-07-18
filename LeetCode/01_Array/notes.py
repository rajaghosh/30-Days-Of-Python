# ============================================================
# TOPIC: Array
# ============================================================
# KEY PATTERNS:
#   - Prefix Sum: precompute cumulative sums for range queries
#   - Kadane's Algorithm: maximum subarray sum
#   - Dutch National Flag: 3-way partition (0s, 1s, 2s)
#   - Buy/Sell Stock: track min so far
#
# TIME COMPLEXITY: Most problems O(n) or O(n log n)
# SPACE COMPLEXITY: O(1) in-place or O(n) for aux arrays
# ============================================================

# --- TEMPLATE: Prefix Sum ---
def prefix_sum(nums):
    prefix = [0] * (len(nums) + 1)
    for i, n in enumerate(nums):
        prefix[i + 1] = prefix[i] + n
    # range sum [l, r] = prefix[r+1] - prefix[l]
    return prefix


# --- TEMPLATE: Kadane's Algorithm (Max Subarray) ---
def max_subarray(nums):
    max_sum = cur_sum = nums[0]
    for n in nums[1:]:
        cur_sum = max(n, cur_sum + n)
        max_sum = max(max_sum, cur_sum)
    return max_sum


# --- TEMPLATE: Dutch National Flag (Sort Colors) ---
def sort_colors(nums):
    lo, mid, hi = 0, 0, len(nums) - 1
    while mid <= hi:
        if nums[mid] == 0:
            nums[lo], nums[mid] = nums[mid], nums[lo]
            lo += 1; mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[hi] = nums[hi], nums[mid]
            hi -= 1


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Two Sum (LC 1)
#   - Best Time to Buy and Sell Stock (LC 121)
#   - Contains Duplicate (LC 217)
#   - Maximum Subarray (LC 53)
#
# Medium:
#   - Product of Array Except Self (LC 238)
#   - Sort Colors (LC 75)
#   - Subarray Sum Equals K (LC 560)
#   - Container With Most Water (LC 11)
#
# Hard:
#   - Trapping Rain Water (LC 42)
#   - First Missing Positive (LC 41)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
