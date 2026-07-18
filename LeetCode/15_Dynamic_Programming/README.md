# Dynamic Programming

## Concept
Dynamic Programming (DP) solves problems by breaking them into overlapping subproblems, solving each once, and storing the result. It applies when a problem has:
1. **Optimal substructure** — optimal solution uses optimal solutions to subproblems
2. **Overlapping subproblems** — same subproblems are computed repeatedly

**Top-down (Memoization):** recursion + cache  
**Bottom-up (Tabulation):** fill a table iteratively (usually preferred — no recursion overhead)

## Core Patterns

| Pattern | Recurrence | Classic problem |
|---------|-----------|----------------|
| Linear DP | `dp[i]` depends on `dp[i-1]` | Climbing stairs, house robber |
| 0/1 Knapsack | Include or exclude item | Partition equal subset |
| Unbounded Knapsack | Reuse items | Coin change |
| 2D DP | `dp[i][j]` from `dp[i-1][j]`, `dp[i][j-1]` | LCS, edit distance |
| Interval DP | `dp[i][j]` from sub-intervals | Burst balloons |

## How to Use the Templates

### Climbing Stairs / Fibonacci
```python
climb_stairs(5)   # 8
```
`dp[i] = dp[i-1] + dp[i-2]`. Space-optimized to two variables `a, b`.

### House Robber
```python
rob([2,7,9,3,1])   # 12
```
At each house: either rob it + `dp[i-2]`, or skip it (take `dp[i-1]`). Reduces to two variables.

### Coin Change
```python
coin_change([1,5,11], 15)   # 3  (5+5+5 or 11+1+1+1... wait, 5+5+5=15 is 3 coins)
```
`dp[amount]` = min coins to make `amount`. For each coin, update: `dp[a] = min(dp[a], dp[a-coin]+1)`.

### Longest Common Subsequence
```python
lcs("abcde", "ace")   # 3
```
2D table: `dp[i][j]` = LCS length of `text1[:i]` and `text2[:j]`. If chars match: `dp[i-1][j-1]+1`. Else: `max(dp[i-1][j], dp[i][j-1])`.

### LIS in O(n log n)
```python
lis([10,9,2,5,3,7,101,18])   # 4
```
`tails[i]` = smallest tail of all increasing subsequences of length `i+1`. Binary search to find where to place each number.

## Step-by-Step: Solving a DP Problem

1. **Define `dp[i]` clearly** — what does it represent?
2. **Base case** — smallest valid input (usually `dp[0]` or `dp[0][0]`).
3. **Recurrence** — how does `dp[i]` depend on previous values?
4. **Direction** — fill left-to-right, or right-to-left (knapsack)?
5. **Space optimization** — can a 2D table be reduced to 1D?

## DP Decision Tree
```
Is order important?
  Yes → sequence DP (LIS, LCS)
  No  → subset DP (knapsack)

Are items reusable?
  Yes → unbounded knapsack (coin change)
  No  → 0/1 knapsack (partition subset)

Is there a grid/string pair?
  Yes → 2D DP (edit distance, LCS)
```

## Common Pitfalls
- Knapsack: iterate capacity in **reverse** for 0/1 (no reuse), forward for unbounded (reuse ok)
- Initializing `dp` with wrong base — `float('inf')` for min-cost, `0` for count/max
- 2D DP: indices off by one — `dp[i][j]` usually means first `i` chars of text1, first `j` of text2

## Practice Progression
```
Start here    → Climbing Stairs (LC 70)
Build up      → Coin Change (LC 322)
Intermediate  → Longest Common Subsequence (LC 1143)
Challenge     → Edit Distance (LC 72)
```
