# ============================================================
# TOPIC: Two Pointers
# ============================================================
# KEY PATTERNS:
#   - Opposite ends: lo=0, hi=n-1 → move inward
#   - Same direction: slow/fast (see Linked List for cycle)
#   - 3Sum: fix one, use two pointers on rest
#   - Remove duplicates: read/write pointers
#
# TIME: O(n)  SPACE: O(1)
# ============================================================

# --- TEMPLATE: Two Sum (sorted array) ---
def two_sum_sorted(numbers, target):
    lo, hi = 0, len(numbers) - 1
    while lo < hi:
        s = numbers[lo] + numbers[hi]
        if s == target:
            return [lo + 1, hi + 1]
        elif s < target:
            lo += 1
        else:
            hi -= 1
    return []


# --- TEMPLATE: 3Sum ---
def three_sum(nums):
    nums.sort()
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i-1]:
            continue
        lo, hi = i + 1, len(nums) - 1
        while lo < hi:
            s = nums[i] + nums[lo] + nums[hi]
            if s == 0:
                result.append([nums[i], nums[lo], nums[hi]])
                while lo < hi and nums[lo] == nums[lo+1]: lo += 1
                while lo < hi and nums[hi] == nums[hi-1]: hi -= 1
                lo += 1; hi -= 1
            elif s < 0:
                lo += 1
            else:
                hi -= 1
    return result


# --- TEMPLATE: Remove Duplicates In-Place ---
def remove_duplicates(nums):
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1
    return write


# --- TEMPLATE: Trapping Rain Water ---
def trap(height):
    lo, hi = 0, len(height) - 1
    left_max = right_max = water = 0
    while lo < hi:
        if height[lo] < height[hi]:
            if height[lo] >= left_max:
                left_max = height[lo]
            else:
                water += left_max - height[lo]
            lo += 1
        else:
            if height[hi] >= right_max:
                right_max = height[hi]
            else:
                water += right_max - height[hi]
            hi -= 1
    return water


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Valid Palindrome (LC 125)
#   - Remove Duplicates from Sorted Array (LC 26)
#   - Move Zeroes (LC 283)
#
# Medium:
#   - Two Sum II (LC 167)
#   - 3Sum (LC 15)
#   - Container With Most Water (LC 11)
#
# Hard:
#   - Trapping Rain Water (LC 42)
#   - 4Sum (LC 18)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
