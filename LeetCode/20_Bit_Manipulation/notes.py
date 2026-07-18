# ============================================================
# TOPIC: Bit Manipulation
# ============================================================
# KEY TRICKS:
#   - x & (x-1)   → clear lowest set bit
#   - x & (-x)    → isolate lowest set bit
#   - x ^ x = 0   → XOR cancels duplicates
#   - x ^ 0 = x   → XOR identity
#   - n & 1       → check odd/even
#   - n >> 1      → divide by 2
#   - n << 1      → multiply by 2
#
# BITMASK DP: state = subset represented as int
# ============================================================

# --- TEMPLATE: Single Number (XOR trick) ---
def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result


# --- TEMPLATE: Count Set Bits (Hamming Weight) ---
def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1   # clear lowest set bit
        count += 1
    return count


# --- TEMPLATE: Power of Two ---
def is_power_of_two(n):
    return n > 0 and (n & (n-1)) == 0


# --- TEMPLATE: Missing Number ---
def missing_number(nums):
    n = len(nums)
    return n * (n+1) // 2 - sum(nums)
    # or XOR version:
    # result = len(nums)
    # for i, n in enumerate(nums): result ^= i ^ n
    # return result


# --- TEMPLATE: Subsets via Bitmask ---
def all_subsets(nums):
    n = len(nums)
    result = []
    for mask in range(1 << n):
        subset = [nums[i] for i in range(n) if mask & (1 << i)]
        result.append(subset)
    return result


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Single Number (LC 136)
#   - Number of 1 Bits (LC 191)
#   - Power of Two (LC 231)
#   - Missing Number (LC 268)
#   - Reverse Bits (LC 190)
#
# Medium:
#   - Single Number II (LC 137)
#   - Sum of Two Integers (LC 371)
#   - Counting Bits (LC 338)
#
# Hard:
#   - Maximum XOR of Two Numbers in an Array (LC 421)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
