import pytest
import sympy

from primelab import (
    fermat_test,
    is_prime,
    is_prime_trial,
    miller_rabin_trace,
    miller_rabin_witness,
    sieve,
)

CARMICHAEL = [561, 1105, 1729, 2465, 2821, 6601, 8911]


def test_trial_division_small():
    assert [k for k in range(30) if is_prime_trial(k)] == sieve(29).tolist()


def test_fermat_catches_15():
    # 2^14 mod 15 = 4, not 1, so 2 is a Fermat witness for 15
    assert pow(2, 14, 15) == 4
    assert not fermat_test(15, 2)


@pytest.mark.parametrize("n", CARMICHAEL)
def test_carmichael_fools_fermat(n):
    # A Carmichael number passes Fermat's test for every coprime base...
    assert fermat_test(n, 2)
    # ...but Miller-Rabin is not fooled
    assert not is_prime(n)


def test_miller_rabin_trace_561():
    # 560 = 2^4 * 35, so the trace is 2^35, 2^70, 2^140, 2^280, 2^560 (mod 561)
    assert miller_rabin_trace(561, 2) == [263, 166, 67, 1, 1]
    # 67^2 = 1 but 67 != +-1: a non-trivial square root of 1 => composite
    assert miller_rabin_witness(561, 2)


def test_miller_rabin_trace_prime():
    # For a prime the trace starts at 1 or hits n - 1 = -1
    trace = miller_rabin_trace(97, 5)
    assert trace[0] == 1 or 96 in trace


def test_is_prime_matches_sieve():
    primes = set(sieve(100_000).tolist())
    assert all(is_prime(k) == (k in primes) for k in range(100_001))


@pytest.mark.parametrize(
    "n",
    [
        2**61 - 1,  # Mersenne prime
        2**89 - 1,  # Mersenne prime
        1_000_000_007,
        3_317_044_064_679_887_385_961_981,  # composite: see test below
        2**127 - 1,  # Mersenne prime above the deterministic bound
        (2**31 - 1) * (2**61 - 1),  # product of two primes
    ],
)
def test_large_numbers_against_sympy(n):
    assert is_prime(n) == sympy.isprime(n)


def test_is_prime_rejects_small_non_primes():
    assert not any(is_prime(k) for k in (-7, 0, 1, 4, 9))


def test_first_13_bases_are_fooled_at_the_bound():
    # The deterministic bound is itself the smallest strong pseudoprime to
    # the first 13 prime bases: all 13 say "maybe prime"...
    n = 3_317_044_064_679_887_385_961_981
    assert n == 1_287_836_182_261 * 2_575_672_364_521
    assert not any(
        miller_rabin_witness(n, a)
        for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    )
    # ...but base 43 proves it composite, so is_prime gets it right.
    assert miller_rabin_witness(n, 43)
    assert not is_prime(n)


def test_accepts_numpy_integers():
    import numpy as np

    assert is_prime(np.int64(97)) and not is_prime(np.int64(561))
    assert is_prime_trial(np.int64(97))
    assert fermat_test(np.int64(561), np.int64(2))
    assert miller_rabin_trace(np.int64(561), 2) == [263, 166, 67, 1, 1]
