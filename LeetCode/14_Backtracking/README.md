# Backtracking

## Concept
Backtracking is a recursive strategy for building solutions incrementally. At each step, you make a choice, explore further, and then **undo** the choice (backtrack) before trying the next option. It is a controlled brute-force — you explore only paths that can lead to a valid solution and prune the rest.

**Pattern:** Choose → Explore → Unchoose

## Core Ideas

| Problem type | Pruning strategy | Time |
|-------------|-----------------|------|
| Subsets | Use `start` index to avoid reuse | O(2ⁿ) |
| Permutations | Remove chosen element from remaining | O(n!) |
| Combination Sum | Sort + stop early when candidate > remaining | O(2ⁿ) |
| N-Queens | Track columns, diagonals as sets | O(n!) |

## How to Use the Templates

### Subsets
```python
subsets([1,2,3])
# [[], [1], [1,2], [1,2,3], [1,3], [2], [2,3], [3]]
```
At each recursive call, record the current `path` as a valid subset. Pass `start` to avoid revisiting earlier elements.

### Permutations
```python
permutations([1,2,3])
# [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```
Unlike subsets, all orderings matter. No `start` index — instead, remove the chosen element from `remaining` and restore it after.

### Combination Sum (Reuse Allowed)
```python
combination_sum([2,3,6,7], target=7)
# [[2,2,3],[7]]
```
Sort candidates first. Pass `start=i` (not `i+1`) to allow reuse of same element. Break early when `candidates[i] > remaining`.

### N-Queens
```python
solve_n_queens(4)
# [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
```
Track occupied columns and diagonals with sets. A cell `(row, col)` is on diagonal `row-col` and anti-diagonal `row+col`.

## Step-by-Step: Solving a Backtracking Problem

1. **Define the state** — what does `path` represent at each recursive call?
2. **Define the base case** — when is `path` a complete solution?
3. **Define choices** — what can you add to `path` at each step?
4. **Prune** — when can you stop exploring early?
5. **Undo** — always `path.pop()` after the recursive call.

## Backtracking Template
```python
def backtrack(start, path):
    if is_complete(path):
        result.append(list(path))   # copy, not reference
        return
    for choice in get_choices(start):
        if not is_valid(choice):    # prune
            continue
        path.append(choice)         # choose
        backtrack(next_start, path) # explore
        path.pop()                  # unchoose
```

## Common Pitfalls
- `result.append(path)` appends a reference — use `result.append(list(path))` or `path[:]`
- Skipping duplicates in Combination Sum II or Subsets II: sort first, then `if i > start and nums[i] == nums[i-1]: continue`
- N-Queens diagonals: `row - col` and `row + col` are the two diagonal identifiers

## Practice Progression
```
Start here    → Subsets (LC 78)
Build up      → Permutations (LC 46)
Intermediate  → Combination Sum (LC 39)
Challenge     → N-Queens (LC 51)
```
