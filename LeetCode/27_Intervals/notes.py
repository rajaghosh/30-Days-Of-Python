# ============================================================
# TOPIC: Intervals
# ============================================================
# KEY PATTERNS:
#   - Sort by start time
#   - Merge overlapping: [a,b] and [c,d] overlap if c <= b
#   - Meeting rooms: use min-heap of end times
#   - Insert interval: find overlap range, merge
#
# TIME: O(n log n) for sort-based approaches
# ============================================================

import heapq

# --- TEMPLATE: Merge Intervals ---
def merge(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


# --- TEMPLATE: Insert Interval ---
def insert(intervals, new_interval):
    result = []
    i = 0
    # add all non-overlapping intervals before new_interval
    while i < len(intervals) and intervals[i][1] < new_interval[0]:
        result.append(intervals[i]); i += 1
    # merge all overlapping intervals
    while i < len(intervals) and intervals[i][0] <= new_interval[1]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1
    result.append(new_interval)
    result.extend(intervals[i:])
    return result


# --- TEMPLATE: Meeting Rooms II (min rooms needed) ---
def min_meeting_rooms(intervals):
    intervals.sort(key=lambda x: x[0])
    heap = []  # min-heap of end times
    for start, end in intervals:
        if heap and heap[0] <= start:
            heapq.heapreplace(heap, end)
        else:
            heapq.heappush(heap, end)
    return len(heap)


# --- TEMPLATE: Non-overlapping Intervals (min removals) ---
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


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Summary Ranges (LC 228)
#
# Medium:
#   - Merge Intervals (LC 56)
#   - Insert Interval (LC 57)
#   - Non-overlapping Intervals (LC 435)
#   - Meeting Rooms II (LC 253)
#   - Minimum Number of Arrows (LC 452)
#
# Hard:
#   - Employee Free Time (LC 759)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
