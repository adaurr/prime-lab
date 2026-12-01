"""primelab: números primos, tests de primalidad y espirales de primos."""

from primelab.primality import (
    fermat_test,
    is_prime,
    is_prime_trial,
    miller_rabin_trace,
    miller_rabin_witness,
)
from primelab.sieve import prime_mask, sieve, sieve_naive
from primelab.spirals import plot_spiral, sacks_coords, ulam_coords, vogel_coords

__version__ = "0.1.0"

__all__ = [
    "fermat_test",
    "is_prime",
    "is_prime_trial",
    "miller_rabin_trace",
    "miller_rabin_witness",
    "plot_spiral",
    "prime_mask",
    "sacks_coords",
    "sieve",
    "sieve_naive",
    "ulam_coords",
    "vogel_coords",
]
