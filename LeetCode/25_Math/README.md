# Math & Number Theory

## Concept
Math problems on LeetCode don't require advanced mathematics — they test your ability to apply a small set of well-known techniques: GCD, prime checking, digit manipulation, and modular arithmetic. Recognize the pattern and apply the right tool.

## Core Techniques

| Technique | Formula / Method | Time |
|-----------|-----------------|------|
| GCD (Euclidean) | `gcd(a,b) = gcd(b, a%b)` | O(log min(a,b)) |
| LCM | `lcm(a,b) = a*b // gcd(a,b)` | O(log min(a,b)) |
| Prime sieve | Cross out multiples of primes up to √n | O(n log log n) |
| Fast power | `x^n = (x²)^(n/2)` recursively | O(log n) |
| Modular inverse | `pow(a, mod-2, mod)` for prime mod | O(log mod) |
| Count trailing zeros | Count factors of 5 in n! | O(log n) |

## How to Use the Templates

### GCD / LCM
```python
gcd(12, 8)           # 4
lcm(4, 6)            # 12
lcm_of_list([4,6,8]) # 24
```
Euclidean algorithm: `gcd(a, b) = gcd(b, a % b)`. Base case: `gcd(a, 0) = a`. Python 3.9+ has `math.gcd` built-in.

### Sieve of Eratosthenes
```python
primes = sieve(30)
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
Mark all multiples of each prime as composite, starting from `i*i` (all smaller multiples already marked by smaller primes).

### Fast Power with Mod
```python
fast_pow(2, 10, 1000)   # 24  (1024 % 1000)
```
Use this for large exponents in modular arithmetic. Python's `pow(base, exp, mod)` does the same natively and is optimized.

### Reverse Integer
```python
reverse_integer(123)    # 321
reverse_integer(-120)   # -21
```
Convert to string, reverse, handle sign and 32-bit overflow check.

## Step-by-Step: Solving a Math Problem

1. **Digit problems** — extract digits with `% 10` and `// 10`, or use `str(n)`.
2. **Divisibility** — think GCD/LCM, check factors up to `sqrt(n)`.
3. **Primes** — sieve for batch, trial division for single number (check up to √n).
4. **Modular arithmetic** — apply mod at each multiply step to prevent overflow.
5. **Overflow** — Python integers are unbounded, but check 32-bit bounds if problem requires it.

## Useful Python Math Built-ins
```python
import math

math.gcd(12, 8)          # 4
math.lcm(4, 6)           # 12  (Python 3.9+)
math.sqrt(16)            # 4.0
math.isqrt(17)           # 4   (integer sqrt, no float)
math.log(8, 2)           # 3.0 (log base 2)
math.ceil(3.2)           # 4
math.floor(3.8)          # 3
pow(2, 10, 1000)         # 24  (fast modular power, built-in)
```

## Common Pitfalls
- `math.sqrt(n)` returns float — use `math.isqrt(n)` for integer square root
- Trailing zeros in n!: count factors of 5, not 2 (5 is rarer than 2)
- Prime check: only need to test divisors up to `int(sqrt(n)) + 1`
- Modular arithmetic: `(a * b) % m ≠ (a % m) * (b % m)` — you must apply mod at each step to avoid overflow in other languages

## Practice Progression
```
Start here    → Palindrome Number (LC 9)
Build up      → Count Primes (LC 204)
Intermediate  → Pow(x, n) (LC 50)
Challenge     → Basic Calculator (LC 224)
```
