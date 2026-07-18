# Bit Manipulation

## Concept
Bit manipulation operates directly on the binary representation of integers. It's fast (single CPU instruction), space-efficient, and enables elegant solutions to problems involving toggling, counting, or partitioning by powers of 2.

Python integers have arbitrary precision and support all bitwise operators.

## Bit Operations Cheatsheet

| Operation | Expression | Result |
|-----------|-----------|--------|
| Check bit `i` | `n & (1 << i)` | Non-zero if bit `i` is set |
| Set bit `i` | `n \| (1 << i)` | Sets bit `i` to 1 |
| Clear bit `i` | `n & ~(1 << i)` | Sets bit `i` to 0 |
| Toggle bit `i` | `n ^ (1 << i)` | Flips bit `i` |
| Clear lowest set bit | `n & (n - 1)` | Removes rightmost 1 |
| Isolate lowest set bit | `n & (-n)` | Keeps only rightmost 1 |
| Check power of 2 | `n > 0 and not (n & (n-1))` | True if power of 2 |
| Count set bits | `bin(n).count('1')` | Hamming weight |

## How to Use the Templates

### Single Number (XOR)
```python
single_number([4,1,2,1,2])   # 4
```
XOR of identical values cancels out (`x ^ x = 0`). XOR all elements — only the unique one remains.

### Count Set Bits (Hamming Weight)
```python
hamming_weight(11)   # 3  (1011 has three 1s)
```
`n & (n-1)` clears the lowest set bit. Count how many times you can do this until `n == 0`.

### Subsets via Bitmask
```python
all_subsets([1, 2, 3])
# [[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]
```
For `n` elements, iterate all `2^n` bitmasks. Bit `i` being set means element `i` is included. This replaces recursive backtracking for subset enumeration.

### Missing Number
```python
missing_number([3,0,1])   # 2
```
XOR `0..n` with all elements. Each present number cancels itself, leaving the missing one.

## Step-by-Step: Solving a Bit Problem

1. **Convert to binary mentally** — draw out a few bits to find the pattern.
2. **XOR for parity/uniqueness** — whenever duplicates cancel, think XOR.
3. **Mask for subset enumeration** — `for mask in range(1 << n)`.
4. **`n & (n-1)` trick** — useful for counting, clearing, or checking powers of 2.
5. **Edge cases** — negative numbers in Python are stored differently from C (no fixed width).

## Visualizing XOR Cancellation
```
nums = [4, 1, 2, 1, 2]

  0100  (4)
^ 0001  (1)
^ 0010  (2)
^ 0001  (1)   ← cancels first 1
^ 0010  (2)   ← cancels first 2
--------
  0100  = 4  ✓
```

## Common Pitfalls
- Python integers have no fixed bit width — `~x = -(x+1)`, not a bitwise flip of 32 bits. Use `x ^ 0xFFFFFFFF` for 32-bit NOT
- `n & (-n)` requires two's complement — works correctly in Python for positive integers
- Bitmask DP: state space is `2^n` — only feasible for `n ≤ 20` or so

## Practice Progression
```
Start here    → Single Number (LC 136)
Build up      → Number of 1 Bits (LC 191)
Intermediate  → Counting Bits (LC 338)
Challenge     → Maximum XOR of Two Numbers (LC 421)
```
