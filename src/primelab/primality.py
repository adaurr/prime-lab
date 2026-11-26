"""Primality tests: trial division, Fermat and Miller-Rabin.

* Trial division is exact but slow: O(sqrt(n)) divisions.
* Fermat's test uses Fermat's little theorem: if p is prime and
  gcd(a, p) = 1, then a^(p-1) = 1 (mod p). If the congruence fails, n is
  certainly composite. Carmichael numbers such as 561 pass it for every
  base coprime to them, so on its own it can be fooled.
* Miller-Rabin adds one more fact: modulo a prime, the only square roots
  of 1 are 1 and -1. Writing n - 1 = 2^s * d (d odd), it squares a^d
  repeatedly; finding x with x^2 = 1 but x != +-1 proves n composite.
  Using the first 13 primes as bases makes it deterministic for every
  n < 3,317,044,064,679,887,385,961,981.
"""

from __future__ import annotations

from math import isqrt
from operator import index

# Bases that make Miller-Rabin deterministic below _MR_BOUND
# (Sorenson & Webster, 2015).
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
_MR_BOUND = 3_317_044_064_679_887_385_961_981
# The bound itself is the first number that fools all 13 bases above
# (it equals 1287836182261 * 2575672364521), so for n >= _MR_BOUND we add
# more bases. That makes failure very unlikely, but it is no longer a proof.
_MR_EXTRA_BASES = (43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)


def is_prime_trial(n: int) -> bool:
    """Exact primality by trial division up to sqrt(n)."""
    n = index(n)  # accept NumPy integers too
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


def fermat_test(n: int, a: int) -> bool:
    """Return True if n passes Fermat's test to base a (n is *probably* prime).

    False means n is certainly composite and a is a "Fermat witness".
    """
    n, a = index(n), index(a)
    if n < 2:
        return False
    if n in (2, 3):
        return True
    return pow(a, n - 1, n) == 1


def _decompose(n: int) -> tuple[int, int]:
    """Write n - 1 = 2^s * d with d odd; return (s, d)."""
    s, d = 0, n - 1
    while d % 2 == 0:
        s += 1
        d //= 2
    return s, d


def miller_rabin_trace(n: int, a: int) -> list[int]:
    """Return the sequence a^d, a^(2d), a^(4d), ..., a^(2^s d) modulo n.

    Useful to follow Miller-Rabin by hand. For a prime n the sequence
    either starts at 1 or reaches n - 1 (that is, -1) before the end.
    """
    n, a = index(n), index(a)
    if n < 3 or n % 2 == 0:
        raise ValueError("n must be an odd integer >= 3")
    s, d = _decompose(n)
    x = pow(a, d, n)
    seq = [x]
    for _ in range(s):
        x = x * x % n
        seq.append(x)
    return seq


def miller_rabin_witness(n: int, a: int) -> bool:
    """Return True if base a proves that the odd number n > 3 is composite."""
    n, a = index(n), index(a)
    s, d = _decompose(n)
    x = pow(a, d, n)
    if x in (1, n - 1):
        return False
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True


def is_prime(n: int) -> bool:
    """Miller-Rabin primality test.

    Deterministic (proven correct) for n < 3.3e24. Above that bound it
    also tries 12 extra bases and answers "strong probable prime to 25
    bases": wrong answers are extremely unlikely but not ruled out.
    """
    n = index(n)  # accept NumPy integers (pow() with a modulus needs Python ints)
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    bases = _MR_BASES if n < _MR_BOUND else _MR_BASES + _MR_EXTRA_BASES
    return not any(miller_rabin_witness(n, a) for a in bases)
