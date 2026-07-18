# ============================================================
# TOPIC: Binary Search
# ============================================================
# KEY PATTERNS:
#   - Classic: sorted array, find target → O(log n)
#   - Left bound: first position where condition is True
#   - Right bound: last position where condition is True
#   - Search on answer space: binary search on result range
#
# INVARIANT: maintain [lo, hi] so answer is always in range
# ============================================================

# --- TEMPLATE: Classic Binary Search ---
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# --- TEMPLATE: Left Bound (first True) ---
def left_bound(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo  # index of first element >= target


# --- TEMPLATE: Search in Rotated Sorted Array ---
def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:           # left half sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                               # right half sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# --- TEMPLATE: Binary Search on Answer ---
def min_eating_speed(piles, h):
    lo, hi = 1, max(piles)
    import math
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(math.ceil(p / mid) for p in piles) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Binary Search (LC 704)
#   - Search Insert Position (LC 35)
#   - Sqrt(x) (LC 69)
#
# Medium:
#   - Search in Rotated Sorted Array (LC 33)
#   - Find Minimum in Rotated Sorted Array (LC 153)
#   - Koko Eating Bananas (LC 875)
#   - Time Based Key-Value Store (LC 981)
#
# Hard:
#   - Median of Two Sorted Arrays (LC 4)
#   - Find in Mountain Array (LC 1095)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
