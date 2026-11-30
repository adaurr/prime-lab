"""Tests de primalidad: división por tentativa, Fermat y Miller-Rabin.

* La división por tentativa es exacta pero lenta: O(sqrt(n)) divisiones.
* El test de Fermat usa el pequeño teorema de Fermat: si p es primo y
  mcd(a, p) = 1, entonces a^(p-1) = 1 (mod p). Si la congruencia falla, n
  es compuesto seguro. Los números de Carmichael, como el 561, lo pasan
  con todas las bases coprimas con ellos, así que por sí solo se le puede engañar.
* Miller-Rabin añade un hecho más: módulo un primo, las únicas raíces
  cuadradas de 1 son 1 y -1. Escribiendo n - 1 = 2^s * d (d impar), eleva
  a^d al cuadrado repetidamente; encontrar x con x^2 = 1 pero x != +-1
  demuestra que n es compuesto. Usar como bases los 13 primeros primos
  lo hace determinista para todo n < 3 317 044 064 679 887 385 961 981.
"""

from __future__ import annotations

from math import isqrt
from operator import index

# Bases que hacen Miller-Rabin determinista por debajo de _MR_BOUND
# (Sorenson y Webster, 2015).
_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
_MR_BOUND = 3_317_044_064_679_887_385_961_981
# La propia cota es el primer número que engaña a las 13 bases anteriores
# (es igual a 1287836182261 * 2575672364521), así que para n >= _MR_BOUND
# añadimos más bases. Así un fallo es muy improbable, pero ya no es una demostración.
_MR_EXTRA_BASES = (43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)


def is_prime_trial(n: int) -> bool:
    """Primalidad exacta por división por tentativa hasta sqrt(n)."""
    n = index(n)  # acepta también enteros de NumPy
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
    """Devuelve True si n pasa el test de Fermat con base a (n es *probablemente* primo).

    False significa que n es compuesto seguro y que a es un "testigo de Fermat".
    """
    n, a = index(n), index(a)
    if n < 2:
        return False
    if n in (2, 3):
        return True
    return pow(a, n - 1, n) == 1


def _decompose(n: int) -> tuple[int, int]:
    """Escribe n - 1 = 2^s * d con d impar; devuelve (s, d)."""
    s, d = 0, n - 1
    while d % 2 == 0:
        s += 1
        d //= 2
    return s, d


def miller_rabin_trace(n: int, a: int) -> list[int]:
    """Devuelve la sucesión a^d, a^(2d), a^(4d), ..., a^(2^s d) módulo n.

    Sirve para seguir Miller-Rabin a mano. Si n es primo, la sucesión
    o empieza en 1 o llega a n - 1 (es decir, -1) antes del final.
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
    """Devuelve True si la base a demuestra que el impar n > 3 es compuesto."""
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
    """Test de primalidad de Miller-Rabin.

    Determinista (con corrección demostrada) para n < 3,3e24. Por encima de
    esa cota prueba además 12 bases extra y responde "probable primo fuerte
    para 25 bases": un error es muy improbable, pero no está descartado.
    """
    n = index(n)  # acepta enteros de NumPy (pow() con módulo necesita enteros de Python)
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    bases = _MR_BASES if n < _MR_BOUND else _MR_BASES + _MR_EXTRA_BASES
    return not any(miller_rabin_witness(n, a) for a in bases)
