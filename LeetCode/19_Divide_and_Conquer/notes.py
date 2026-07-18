# ============================================================
# TOPIC: Divide and Conquer
# ============================================================
# KEY PATTERNS:
#   - Split problem into halves, solve recursively, combine
#   - Base case: problem of size 1 (trivially solved)
#   - Master theorem: T(n) = aT(n/b) + O(n^d)
#
# EXAMPLES: merge sort, binary search, closest pair of points,
#           majority element, Pow(x, n)
# ============================================================

# --- TEMPLATE: Pow(x, n) — Fast Exponentiation ---
def my_pow(x, n):
    if n == 0: return 1
    if n < 0: return 1 / my_pow(x, -n)
    if n % 2 == 0:
        return my_pow(x * x, n // 2)
    return x * my_pow(x * x, n // 2)


# --- TEMPLATE: Majority Element (Boyer-Moore / D&C) ---
def majority_element(nums):
    def helper(lo, hi):
        if lo == hi:
            return nums[lo]
        mid = (lo + hi) // 2
        left = helper(lo, mid)
        right = helper(mid + 1, hi)
        if left == right:
            return left
        left_count  = sum(1 for i in range(lo, hi+1) if nums[i] == left)
        right_count = sum(1 for i in range(lo, hi+1) if nums[i] == right)
        return left if left_count > right_count else right
    return helper(0, len(nums) - 1)


# --- TEMPLATE: Median of Two Sorted Arrays ---
def find_median_sorted_arrays(nums1, nums2):
    # ensure nums1 is the shorter array
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = (m + n + 1) // 2 - i
        max_left1  = float('-inf') if i == 0 else nums1[i-1]
        min_right1 = float('inf')  if i == m else nums1[i]
        max_left2  = float('-inf') if j == 0 else nums2[j-1]
        min_right2 = float('inf')  if j == n else nums2[j]
        if max_left1 <= min_right2 and max_left2 <= min_right1:
            if (m + n) % 2 == 1:
                return max(max_left1, max_left2)
            return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
        elif max_left1 > min_right2:
            hi = i - 1
        else:
            lo = i + 1


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Majority Element (LC 169)
#
# Medium:
#   - Pow(x, n) (LC 50)
#   - Sort an Array (LC 912)
#   - Different Ways to Add Parentheses (LC 241)
#
# Hard:
#   - Median of Two Sorted Arrays (LC 4)
#   - Count of Range Sum (LC 327)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
