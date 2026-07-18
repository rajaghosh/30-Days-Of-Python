# ============================================================
# TOPIC: Tree (Binary Tree & BST)
# ============================================================
# KEY PATTERNS:
#   - DFS: inorder (L-Root-R), preorder (Root-L-R), postorder (L-R-Root)
#   - BFS: level-order using deque
#   - BST property: left < root < right
#   - Path problems: carry running sum via recursion
#
# TIME: O(n)  SPACE: O(h) recursion stack, O(n) BFS queue
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- TEMPLATE: Inorder (iterative) ---
def inorder(root):
    result, stack = [], []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result


# --- TEMPLATE: Level Order BFS ---
def level_order(root):
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:  queue.append(node.left)
            if node.right: queue.append(node.right)
        result.append(level)
    return result


# --- TEMPLATE: Max Depth ---
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


# --- TEMPLATE: Validate BST ---
def is_valid_bst(root, lo=float('-inf'), hi=float('inf')):
    if not root:
        return True
    if not (lo < root.val < hi):
        return False
    return (is_valid_bst(root.left, lo, root.val) and
            is_valid_bst(root.right, root.val, hi))


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Maximum Depth of Binary Tree (LC 104)
#   - Invert Binary Tree (LC 226)
#   - Symmetric Tree (LC 101)
#   - Path Sum (LC 112)
#
# Medium:
#   - Binary Tree Level Order Traversal (LC 102)
#   - Validate Binary Search Tree (LC 98)
#   - Lowest Common Ancestor of BST (LC 235)
#   - Construct Binary Tree from Preorder and Inorder (LC 105)
#
# Hard:
#   - Binary Tree Maximum Path Sum (LC 124)
#   - Serialize and Deserialize Binary Tree (LC 297)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
