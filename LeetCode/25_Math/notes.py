# ============================================================
# TOPIC: Math & Number Theory
# ============================================================
# KEY TOPICS:
#   - GCD / LCM: Euclidean algorithm
#   - Prime sieve: Sieve of Eratosthenes
#   - Modular arithmetic: (a*b) % m = ((a%m)*(b%m)) % m
#   - Fast power: x^n mod m in O(log n)
#   - Digit manipulation: extract digits with % 10 and // 10
#
# ============================================================

import math
from functools import reduce

# --- TEMPLATE: GCD / LCM ---
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

def lcm_of_list(nums):
    return reduce(lcm, nums)


# --- TEMPLATE: Sieve of Eratosthenes ---
def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j] = False
    return [i for i in range(n+1) if is_prime[i]]


# --- TEMPLATE: Fast Power mod ---
def fast_pow(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = result * base % mod
        base = base * base % mod
        exp //= 2
    return result


# --- TEMPLATE: Reverse Integer ---
def reverse_integer(x):
    sign = -1 if x < 0 else 1
    x = abs(x)
    rev = int(str(x)[::-1])
    result = sign * rev
    return result if -(2**31) <= result <= (2**31 - 1) else 0


# --- TEMPLATE: Count Digits ---
def digit_sum(n):
    return sum(int(d) for d in str(abs(n)))


# ============================================================
# PRACTICE PROBLEMS
# ============================================================
# Easy:
#   - Palindrome Number (LC 9)
#   - Reverse Integer (LC 7)
#   - Fizz Buzz (LC 412)
#   - Count Primes (LC 204)
#
# Medium:
#   - Pow(x, n) (LC 50)
#   - Factorial Trailing Zeroes (LC 172)
#   - Excel Sheet Column Number (LC 171)
#
# Hard:
#   - Largest Number (LC 179)
#   - Basic Calculator (LC 224)
# ============================================================

# --- YOUR SOLUTIONS BELOW ---
