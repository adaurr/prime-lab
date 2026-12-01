"""Espirales de primos: se colocan 1, 2, 3, ... sobre una espiral y se resaltan los primos.

* Ulam (1963): enteros en una espiral cuadrada. Los primos se agrupan en
  diagonales, porque muchos polinomios cuadráticos como 4k^2 + 2k + 41 las recorren.
* Sacks (1994): el entero k en coordenadas polares (sqrt(k), 2*pi*sqrt(k)),
  así que los cuadrados perfectos se alinean sobre el semieje x positivo.
* Vogel (1979): el modelo del girasol, k en (sqrt(k), k * ángulo áureo).
  El ángulo áureo 2*pi / phi^2 (unos 137,5 grados) es el giro "más
  irracional", y por eso las semillas se reparten de forma tan uniforme.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from primelab.sieve import prime_mask

GOLDEN_RATIO = (1 + np.sqrt(5)) / 2
GOLDEN_ANGLE = 2 * np.pi / GOLDEN_RATIO**2  # = pi * (3 - sqrt(5)) rad


def ulam_coords(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Coordenadas enteras (x, y) de 1..n en la espiral cuadrada de Ulam.

    El 1 está en el origen y el recorrido va a la derecha, arriba, izquierda
    y abajo con pasos de longitud 1, 1, 2, 2, 3, 3, ... El índice i del
    resultado corresponde al número i + 1.
    """
    xs = np.zeros(n, dtype=int)
    ys = np.zeros(n, dtype=int)
    directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
    x = y = 0
    k, step, turn = 1, 1, 0
    while k < n:
        for _ in range(2):  # cada longitud de paso se usa dos veces
            dx, dy = directions[turn % 4]
            for _ in range(step):
                if k >= n:
                    break
                x += dx
                y += dy
                xs[k], ys[k] = x, y
                k += 1
            turn += 1
        step += 1
    return xs, ys


def sacks_coords(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Coordenadas cartesianas de 1..n en la espiral de Sacks."""
    k = np.arange(1, n + 1)
    r = np.sqrt(k)
    theta = 2 * np.pi * r
    return r * np.cos(theta), r * np.sin(theta)


def vogel_coords(n: int, angle: float = GOLDEN_ANGLE) -> tuple[np.ndarray, np.ndarray]:
    """Coordenadas cartesianas de 1..n en la espiral de girasol de Vogel."""
    k = np.arange(1, n + 1)
    r = np.sqrt(k)
    theta = k * angle
    return r * np.cos(theta), r * np.sin(theta)


def plot_spiral(
    x: np.ndarray,
    y: np.ndarray,
    *,
    ax: plt.Axes | None = None,
    title: str | None = None,
    prime_color: str = "#f5c542",
    other_color: str = "#2b3350",
    background: str = "#0b1020",
    size: float = 2.0,
    show_composites: bool = True,
) -> plt.Axes:
    """Dibuja los números 1..len(x) como puntos y resalta los primos.

    La paleta oscura por defecto hace que los primos parezcan estrellas.
    """
    n = len(x)
    is_p = prime_mask(n)[1:]  # índice i <-> número i + 1
    if ax is None:
        _, ax = plt.subplots(figsize=(6, 6))
    ax.set_facecolor(background)
    if show_composites:
        ax.scatter(x[~is_p], y[~is_p], s=size * 0.5, c=other_color, linewidths=0)
    ax.scatter(x[is_p], y[is_p], s=size, c=prime_color, linewidths=0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    if title:
        ax.set_title(title)
    return ax
