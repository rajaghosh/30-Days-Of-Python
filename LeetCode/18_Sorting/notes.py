# ============================================================
# TOPIC: Sorting
# ============================================================
# KEY PATTERNS:
#   - Merge Sort: stable, O(n log n), divide and conquer
#   - Quick Sort / Quick Select: O(n) avg for kth element
#   - Counting Sort: O(n+k) when range is small
#   - Custom sort key: sorted(arr, key=lambda x: ...)
#
# Python: list.sort() and sorted() use Timsort O(n log n)
# ============================================================

# --- TEMPLATE: Merge Sort ---
def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result


# --- TEMPLATE: Quick Select (Kth Largest) ---
import random

def quick_select(nums, k):
    # returns kth largest
    pivot = random.choice(nums)
    greater = [x for x in nums if x > pivot]
    equal   = [x for x in nums if x == pivot]
    lesser  = [x for x in nums if x < pivot]
    if k <= len(greater):
        return quick_select(greater, k)
    elif k <= len(greater) + len(equal):
        return pivot
    else:
        return quick_select(lesser, k - len(greater) - len(equal))


# --- TEMPLATE: Counting Sort ---
def counting_sort(nums):
    if not nums: return []
    offset = min(nums)
    size = max(nums) - offset + 1
    count = [0] * size
    for n in nums:
        count[n - offset] += 1
    result = []
    for i, c in enumerate(count):
        result.extend([i + offset] * c)
    return result


# --- TEMPLATE: Custom Sort (Meeting Rooms) ---
def can_attend_meetings(intervals):
    intervals.sort(key=lambda x: x[0])
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:
            return False
    return True


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Sort Colors (LC 75)
#   - Merge Sorted Array (LC 88)
#
# Medium:
#   - Sort an Array (LC 912)
#   - Meeting Rooms II (LC 253)
#   - Largest Number (LC 179)
#   - Kth Largest Element in an Array (LC 215)
#
# Hard:
#   - Count of Smaller Numbers After Self (LC 315) — merge sort
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
