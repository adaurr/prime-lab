"""Criba de Eratóstenes: genera todos los primos hasta n.

Idea: se escriben los números 2..n y, para cada primo p, se tachan sus
múltiplos. Lo que nunca se tacha es primo. Basta con cribar con
p <= sqrt(n): un compuesto m <= n siempre tiene un factor <= sqrt(m) <= sqrt(n),
así que para entonces ya estará tachado.

Coste: O(n log log n) en tiempo y O(n) en memoria.
"""

from __future__ import annotations

import numpy as np


def prime_mask(n: int) -> np.ndarray:
    """Devuelve un array booleano ``mask`` de longitud n + 1 con ``mask[k]`` True si y solo si k es primo.

    Vectorizada con NumPy: tachar los múltiplos de p es una sola
    asignación por rebanada ``mask[p*p::p] = False`` en lugar de un bucle de Python.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    mask = np.ones(n + 1, dtype=bool)
    mask[: min(2, n + 1)] = False  # 0 y 1 no son primos
    for p in range(2, int(n**0.5) + 1):
        if mask[p]:
            # Empezamos en p*p: los múltiplos menores k*p (k < p) ya se
            # tacharon con los factores primos de k.
            mask[p * p :: p] = False
    return mask


def sieve(n: int) -> np.ndarray:
    """Devuelve todos los primos <= n como un array de enteros de NumPy."""
    return np.flatnonzero(prime_mask(n))


def sieve_naive(n: int) -> list[int]:
    """Criba en Python puro, para comparar con la versión vectorizada."""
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
