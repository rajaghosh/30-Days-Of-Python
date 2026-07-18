# ============================================================
# TOPIC: Trie (Prefix Tree)
# ============================================================
# KEY PATTERNS:
#   - Insert word letter by letter into nested nodes
#   - Search: traverse nodes, check end_of_word flag
#   - StartsWith: traverse without checking end_of_word
#   - Used for: autocomplete, spell-check, word search
#
# TIME: O(m) per op where m = word length  SPACE: O(n*m)
# ============================================================

# --- TEMPLATE: Trie with dict children ---
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.end_of_word = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.end_of_word

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True


# --- TEMPLATE: Word Search II (Trie + DFS on board) ---
def find_words(board, words):
    trie = Trie()
    for w in words:
        trie.insert(w)

    rows, cols = len(board), len(board[0])
    result = set()

    def dfs(node, r, c, path):
        if node.end_of_word:
            result.add(path)
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        ch = board[r][c]
        if ch not in node.children:
            return
        board[r][c] = '#'
        for dr, dc in [(0,1),(0,-1),(1,0),(-1,0)]:
            dfs(node.children[ch], r+dr, c+dc, path+ch)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            dfs(trie.root, r, c, "")
    return list(result)


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Medium:
#   - Implement Trie (LC 208)
#   - Design Add and Search Words (LC 211)
#   - Replace Words (LC 648)
#   - Map Sum Pairs (LC 677)
#
# Hard:
#   - Word Search II (LC 212)
#   - Palindrome Pairs (LC 336)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
