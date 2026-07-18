# Hash Table

## Concept
A hash table maps keys to values in O(1) average time for get, set, and delete. In Python, `dict` and `set` are hash tables. They trade memory for speed and are the go-to tool for eliminating nested loops.

**Rule of thumb:** if you're doing O(n²) with nested loops, ask "can I store something in a dict during the first pass to answer lookups in O(1)?"

## Core Ideas

| Technique | When to use | Time |
|-----------|------------|------|
| Complement lookup | Two Sum — store seen values | O(n) |
| Frequency count | Anagram, top-K, majority element | O(n) |
| Index map | Store value→index for fast lookup | O(n) |
| Grouping | Group anagrams by canonical key | O(n) |

## How to Use the Templates

### Two Sum
```python
two_sum([2, 7, 11, 15], 9)   # [0, 1]
```
Single pass: for each `n`, check if `target - n` was seen before. If yes, return indices. If no, store `n → index`.

### Top K Frequent
```python
top_k_frequent([1,1,1,2,2,3], k=2)   # [1, 2]
```
Count frequencies with `Counter`, then use `most_common(k)` which internally uses a heap.

### Longest Consecutive Sequence
```python
longest_consecutive([100,4,200,1,3,2])   # 4  (sequence: 1,2,3,4)
```
Key insight: only start counting from the beginning of a sequence (`n-1` not in set). This avoids counting subsequences multiple times.

## Step-by-Step: Solving a Hash Table Problem

1. **Identify the lookup** — what are you searching for at each step?
2. **Decide the key** — what uniquely identifies a group or entry?
3. **Single vs two-pass** — two-sum needs one pass; some problems need a full first pass to build the map.
4. **`defaultdict` vs regular dict** — use `defaultdict(list)` for grouping, `defaultdict(int)` for counting.
5. **Edge cases** — duplicate keys, key not found, empty input.

## Python Hash Table Cheatsheet
```python
from collections import Counter, defaultdict

# Frequency count
freq = Counter("hello")          # {'l': 2, 'h': 1, 'e': 1, 'o': 1}
freq.most_common(2)              # [('l', 2), ('h', 1)]

# Grouping
groups = defaultdict(list)
groups["key"].append("value")    # no KeyError

# Safe get with default
d = {}
d.get("missing", 0)             # 0 instead of KeyError
```

## Common Pitfalls
- Mutable objects (lists) can't be dict keys — use `tuple(sorted(s))` for anagram keys
- `Counter` subtraction removes zero/negative counts — use `Counter` arithmetic carefully
- Hash collisions are rare but exist — if keys are adversarial, consider sorted containers

## Practice Progression
```
Start here    → Two Sum (LC 1)
Build up      → Valid Anagram (LC 242)
Intermediate  → Top K Frequent Elements (LC 347)
Challenge     → Longest Consecutive Sequence (LC 128)
```
