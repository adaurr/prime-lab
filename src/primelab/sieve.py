"""Sieve of Eratosthenes: generate every prime up to n.

Idea: write down 2..n, then for each prime p cross out its multiples.
Whatever is never crossed out is prime. We only need to sieve with
p <= sqrt(n): a composite m <= n always has a factor <= sqrt(m) <= sqrt(n),
so it has already been crossed out by then.

Complexity: O(n log log n) time and O(n) memory.
"""

from __future__ import annotations

import numpy as np


def prime_mask(n: int) -> np.ndarray:
    """Return a boolean array ``mask`` of length n + 1 with ``mask[k]`` True iff k is prime.

    Vectorised with NumPy: crossing out the multiples of p is a single
    slice assignment ``mask[p*p::p] = False`` instead of a Python loop.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    mask = np.ones(n + 1, dtype=bool)
    mask[: min(2, n + 1)] = False  # 0 and 1 are not prime
    for p in range(2, int(n**0.5) + 1):
        if mask[p]:
            # Start at p*p: smaller multiples k*p (k < p) were already
            # crossed out by the prime factors of k.
            mask[p * p :: p] = False
    return mask


def sieve(n: int) -> np.ndarray:
    """Return all primes <= n as a NumPy integer array."""
    return np.flatnonzero(prime_mask(n))


def sieve_naive(n: int) -> list[int]:
    """Pure-Python sieve, kept for comparison with the vectorised version."""
    if n < 2:
        return []
    is_p = [True] * (n + 1)
    is_p[0] = is_p[1] = False
    p = 2
    while p * p <= n:
        if is_p[p]:
            for multiple in range(p * p, n + 1, p):
                is_p[multiple] = False
        p += 1
    return [k for k, flag in enumerate(is_p) if flag]
