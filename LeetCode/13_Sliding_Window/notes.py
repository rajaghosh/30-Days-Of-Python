# ============================================================
# TOPIC: Sliding Window
# ============================================================
# KEY PATTERNS:
#   - Fixed size: move window of size k one step at a time
#   - Variable size: expand right, shrink left when invalid
#   - Use a hashmap/counter to track window state
#
# TIME: O(n)  SPACE: O(k) for window state
# ============================================================

from collections import defaultdict

# --- TEMPLATE: Fixed Window (Max Sum Subarray of size k) ---
def max_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        best = max(best, window_sum)
    return best


# --- TEMPLATE: Variable Window (Longest without repeating) ---
def length_of_longest_substring(s):
    seen = {}
    lo = best = 0
    for hi, ch in enumerate(s):
        if ch in seen and seen[ch] >= lo:
            lo = seen[ch] + 1
        seen[ch] = hi
        best = max(best, hi - lo + 1)
    return best


# --- TEMPLATE: Variable Window with Counter ---
def min_window_substring(s, t):
    need = defaultdict(int)
    for ch in t:
        need[ch] += 1
    have, total = 0, len(need)
    window = defaultdict(int)
    lo = 0
    result = ""
    for hi, ch in enumerate(s):
        window[ch] += 1
        if ch in need and window[ch] == need[ch]:
            have += 1
        while have == total:
            if not result or hi - lo + 1 < len(result):
                result = s[lo:hi+1]
            window[s[lo]] -= 1
            if s[lo] in need and window[s[lo]] < need[s[lo]]:
                have -= 1
            lo += 1
    return result


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Maximum Average Subarray I (LC 643)
#   - Contains Duplicate II (LC 219)
#
# Medium:
#   - Longest Substring Without Repeating Characters (LC 3)
#   - Longest Repeating Character Replacement (LC 424)
#   - Permutation in String (LC 567)
#   - Fruit Into Baskets (LC 904)
#
# Hard:
#   - Minimum Window Substring (LC 76)
#   - Sliding Window Maximum (LC 239)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
