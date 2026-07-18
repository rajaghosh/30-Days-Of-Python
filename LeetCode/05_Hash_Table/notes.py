# ============================================================
# TOPIC: Hash Table
# ============================================================
# KEY PATTERNS:
#   - Frequency counting with Counter
#   - Index mapping: store val -> index
#   - Two-sum pattern: complement lookup
#   - Grouping: defaultdict(list)
#
# TIME: O(1) avg for get/set  SPACE: O(n)
# ============================================================

from collections import Counter, defaultdict

# --- TEMPLATE: Two Sum ---
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []


# --- TEMPLATE: Frequency Count ---
def top_k_frequent(nums, k):
    count = Counter(nums)
    return [x for x, _ in count.most_common(k)]


# --- TEMPLATE: Longest Consecutive Sequence ---
def longest_consecutive(nums):
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:   # start of a sequence
            length = 1
            while n + length in num_set:
                length += 1
            best = max(best, length)
    return best


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Two Sum (LC 1)
#   - Valid Anagram (LC 242)
#   - Contains Duplicate (LC 217)
#   - Ransom Note (LC 383)
#
# Medium:
#   - Group Anagrams (LC 49)
#   - Top K Frequent Elements (LC 347)
#   - Longest Consecutive Sequence (LC 128)
#   - Subarray Sum Equals K (LC 560)
#
# Hard:
#   - All O'one Data Structure (LC 432)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
