import numpy as np
import pytest

from primelab import is_prime_trial, prime_mask, sieve, sieve_naive


def test_first_primes():
    assert sieve(30).tolist() == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


@pytest.mark.parametrize("n", [0, 1, 2, 3, 4])
def test_small_edge_cases(n):
    assert sieve(n).tolist() == [p for p in (2, 3) if p <= n]


def test_vectorised_matches_naive():
    assert sieve(10_000).tolist() == sieve_naive(10_000)


def test_matches_trial_division():
    mask = prime_mask(5_000)
    assert all(mask[k] == is_prime_trial(k) for k in range(5_001))


def test_prime_counting_values():
    # pi(10^k) are classic known values
    assert len(sieve(10**3)) == 168
    assert len(sieve(10**6)) == 78_498


def test_negative_raises():
    with pytest.raises(ValueError):
        prime_mask(-1)


def test_mask_dtype_and_length():
    mask = prime_mask(100)
    assert mask.dtype == np.bool_
    assert len(mask) == 101
