# Trie (Prefix Tree)

## Concept
A Trie is a tree where each path from root to a node spells out a string. Each node's children are a dictionary of characters. It is the ideal data structure for problems involving prefix lookups, autocomplete, and word dictionaries.

A key advantage over a hash set: a Trie lets you check if any word in a large dictionary starts with a given prefix in O(m) time, where m is the prefix length — regardless of how many words are stored.

## Core Ideas

| Operation | Description | Time |
|-----------|-------------|------|
| `insert(word)` | Walk character by character, create nodes | O(m) |
| `search(word)` | Walk and check `end_of_word` at last node | O(m) |
| `starts_with(prefix)` | Walk without checking `end_of_word` | O(m) |
| Wildcard search | DFS with `.` matching any character | O(m × 26) |

## How to Use the Templates

### Basic Trie
```python
t = Trie()
t.insert("apple")
t.search("apple")       # True
t.search("app")         # False
t.starts_with("app")    # True
t.insert("app")
t.search("app")         # True
```

### Word Search II (Trie + Board DFS)
```python
board = [["o","a","a","n"],
         ["e","t","a","e"],
         ["i","h","k","r"],
         ["i","f","l","v"]]
words = ["oath","pea","eat","rain"]
find_words(board, words)   # ["oath", "eat"]
```
Build a Trie from all words, then DFS each cell on the board. At each step, check if the current prefix exists in the Trie. Prune branches that don't match any word prefix.

## Step-by-Step: Solving a Trie Problem

1. **Build the Trie first** — insert all words from the dictionary.
2. **Query** — walk the Trie character by character for each query.
3. **Wildcard?** — if `.` or `*` is allowed, use DFS/recursion through all children.
4. **Pruning in Word Search** — delete `end_of_word` after finding a word to avoid duplicates.
5. **Edge cases** — empty string insert, search for prefix that is also a full word.

## Visualizing a Trie
```
After inserting "apple" and "app":

root
 └── 'a'
      └── 'p'
           └── 'p'  ← end_of_word=True  (for "app")
                └── 'l'
                     └── 'e'  ← end_of_word=True  (for "apple")
```

## Memory Optimization
For lowercase English letters only, replace `dict` children with a fixed array of 26:
```python
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.end_of_word = False

# Access: node.children[ord(ch) - ord('a')]
```
This uses more memory per node but has better cache performance.

## Common Pitfalls
- Forgetting to set `end_of_word = True` at the last character of insert
- Confusing `search` (exact match) with `starts_with` (prefix match)
- In Word Search, marking visited cells — restore the cell after DFS returns

## Practice Progression
```
Start here    → Implement Trie (LC 208)
Build up      → Design Add and Search Words (LC 211)
Intermediate  → Replace Words (LC 648)
Challenge     → Word Search II (LC 212)
```
