# ============================================================
# TOPIC: Dynamic Programming
# ============================================================
# KEY PATTERNS:
#   - 1D DP: Fibonacci, climbing stairs, house robber
#   - 2D DP: LCS, edit distance, grid paths
#   - 0/1 Knapsack: include or exclude each item
#   - Unbounded Knapsack: coin change (reuse items)
#   - Interval DP: burst balloons, matrix chain
#
# APPROACH: define dp[i] meaning → base case → recurrence
# ============================================================

# --- TEMPLATE: Climbing Stairs (Fibonacci) ---
def climb_stairs(n):
    if n <= 2: return n
    a, b = 1, 2
    for _ in range(3, n+1):
        a, b = b, a + b
    return b


# --- TEMPLATE: House Robber ---
def rob(nums):
    prev2 = prev1 = 0
    for n in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + n)
    return prev1


# --- TEMPLATE: 0/1 Knapsack ---
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [0] * (capacity + 1)
    for i in range(n):
        for c in range(capacity, weights[i]-1, -1):  # reverse to avoid reuse
            dp[c] = max(dp[c], dp[c - weights[i]] + values[i])
    return dp[capacity]


# --- TEMPLATE: Coin Change (Unbounded Knapsack) ---
def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for a in range(coin, amount + 1):
            dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


# --- TEMPLATE: Longest Common Subsequence ---
def lcs(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


# --- TEMPLATE: Longest Increasing Subsequence (O(n log n)) ---
def lis(nums):
    from bisect import bisect_left
    tails = []
    for n in nums:
        pos = bisect_left(tails, n)
        if pos == len(tails):
            tails.append(n)
        else:
            tails[pos] = n
    return len(tails)


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Climbing Stairs (LC 70)
#   - House Robber (LC 198)
#   - Maximum Subarray (LC 53)
#
# Medium:
#   - Coin Change (LC 322)
#   - Longest Common Subsequence (LC 1143)
#   - Word Break (LC 139)
#   - Unique Paths (LC 62)
#   - Jump Game (LC 55)
#   - Partition Equal Subset Sum (LC 416)
#
# Hard:
#   - Edit Distance (LC 72)
#   - Burst Balloons (LC 312)
#   - Regular Expression Matching (LC 10)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
