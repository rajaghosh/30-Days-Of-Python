# String

## Concept
Strings in Python are immutable sequences of characters. Most LeetCode string problems reduce to one of: pattern matching, character frequency comparison, or substring search. Since strings are immutable, building a result string with `+` inside a loop is O(n²) — always use a list and `"".join()`.

## Core Ideas

| Technique | When to use | Time |
|-----------|------------|------|
| Two Pointers | Palindrome check, reverse | O(n) |
| Frequency Map (Counter) | Anagram detection, permutation check | O(n) |
| Sliding Window | Longest/shortest substring with constraint | O(n) |
| Sorting chars | Canonical form for grouping anagrams | O(n log n) |

## How to Use the Templates

### Palindrome Check
```python
is_palindrome("A man, a plan, a canal: Panama")  # True
```
Strips non-alphanumeric, lowercases, then compares with its reverse. Two-pointer version avoids creating a copy.

### Group Anagrams
```python
groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
# [["eat","tea","ate"], ["tan","nat"], ["bat"]]
```
Key insight: anagrams share the same sorted character tuple. Use that as a dict key.

### Anagram Check
```python
is_anagram("anagram", "nagaram")  # True
```
`Counter(s) == Counter(t)` in one line. For follow-up with Unicode, use `defaultdict(int)` manually.

## Step-by-Step: Solving a String Problem

1. **Clarify input** — lowercase only? Unicode? Spaces allowed?
2. **Think character frequency** — most string problems are frequency problems in disguise.
3. **Choose window type** — fixed size (permutation) or variable (longest without repeat).
4. **Build result** — use list + `join`, never `+=` in a loop.
5. **Edge cases** — empty string, single char, all same chars.

## Common Pitfalls
- `s += char` in a loop is O(n²) — use `list.append` + `"".join`
- `str.lower()` vs `str.casefold()` — use `casefold` for proper Unicode
- Forgetting that Python slicing `s[l:r]` creates a copy — avoid in tight loops

## Practice Progression
```
Start here    → Valid Anagram (LC 242)
Build up      → Longest Substring Without Repeating Characters (LC 3)
Intermediate  → Group Anagrams (LC 49)
Challenge     → Minimum Window Substring (LC 76)
```
