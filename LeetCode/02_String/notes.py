# ============================================================
# TOPIC: String
# ============================================================
# KEY PATTERNS:
#   - Two pointers for palindrome checks
#   - Sliding window for substring problems
#   - Frequency map (Counter) for anagram problems
#   - KMP / Rabin-Karp for pattern matching
#
# USEFUL BUILTINS: str.split, str.join, collections.Counter
# ============================================================

from collections import Counter

# --- TEMPLATE: Check Palindrome ---
def is_palindrome(s):
    s = [c.lower() for c in s if c.isalnum()]
    return s == s[::-1]


# --- TEMPLATE: Longest Common Prefix ---
def longest_common_prefix(strs):
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
    return prefix


# --- TEMPLATE: Anagram Check ---
def is_anagram(s, t):
    return Counter(s) == Counter(t)


# --- TEMPLATE: Group Anagrams ---
def group_anagrams(strs):
    groups = {}
    for s in strs:
        key = tuple(sorted(s))
        groups.setdefault(key, []).append(s)
    return list(groups.values())


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Valid Anagram (LC 242)
#   - Reverse String (LC 344)
#   - Valid Palindrome (LC 125)
#   - Longest Common Prefix (LC 14)
#
# Medium:
#   - Longest Substring Without Repeating Characters (LC 3)
#   - Group Anagrams (LC 49)
#   - Longest Palindromic Substring (LC 5)
#   - String to Integer atoi (LC 8)
#
# Hard:
#   - Minimum Window Substring (LC 76)
#   - Regular Expression Matching (LC 10)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
