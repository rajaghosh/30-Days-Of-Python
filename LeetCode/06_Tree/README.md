# Tree (Binary Tree & BST)

## Concept
A binary tree is a hierarchical structure where each node has at most two children (`left`, `right`). A Binary Search Tree (BST) adds the invariant: `left.val < node.val < right.val`, enabling O(log n) search in a balanced tree.

Most tree problems decompose naturally into recursion: solve for left subtree, solve for right subtree, combine.

## Core Ideas

| Traversal | Order | Use case |
|-----------|-------|----------|
| Inorder (L-Root-R) | Sorted output for BST | Validate BST, kth smallest |
| Preorder (Root-L-R) | Copy/serialize tree | Construct tree, serialize |
| Postorder (L-R-Root) | Delete/evaluate | Calculate height, path sum |
| Level Order (BFS) | Level-by-level | Level averages, zigzag |

## How to Use the Templates

### Inorder (Iterative)
```python
result = inorder(root)   # returns sorted list for BST
```
Uses an explicit stack. Push left children until `None`, then process and go right. Avoids recursion stack overflow on deep trees.

### Level Order BFS
```python
levels = level_order(root)
# [[3], [9,20], [15,7]]
```
Use `deque`. At each step, process exactly `len(queue)` nodes — those are all on the same level.

### Max Depth
```python
depth = max_depth(root)
```
Classic recursion: `1 + max(left_depth, right_depth)`. Base case: `None` returns 0.

### Validate BST
```python
is_valid_bst(root)
```
Pass down valid range `(lo, hi)`. Each node's value must be strictly inside this range. Left subtree gets `hi=root.val`, right gets `lo=root.val`.

## Step-by-Step: Solving a Tree Problem

1. **Choose traversal** — do you need parent before children (preorder)? Children before parent (postorder)? Level info (BFS)?
2. **Define the recursive return** — what does your helper function return? (depth, bool, value, tuple?)
3. **Base case** — what happens when node is `None`?
4. **Combine** — how do left and right subtree results combine into the answer for the current node?
5. **Global vs return** — some problems (max path sum) need a global variable updated during recursion.

## Visualizing Tree Traversals
```
        1
       / \
      2   3
     / \
    4   5

Inorder:   4 → 2 → 5 → 1 → 3
Preorder:  1 → 2 → 4 → 5 → 3
Postorder: 4 → 5 → 2 → 3 → 1
Level:     [1], [2,3], [4,5]
```

## Common Pitfalls
- Accessing `.left` or `.right` without checking node is not `None`
- Confusing inorder of BST (sorted) with inorder of general tree
- For path problems, the recursive return and the global answer update are different things

## Practice Progression
```
Start here    → Maximum Depth of Binary Tree (LC 104)
Build up      → Invert Binary Tree (LC 226)
Intermediate  → Binary Tree Level Order Traversal (LC 102)
Challenge     → Binary Tree Maximum Path Sum (LC 124)
```
