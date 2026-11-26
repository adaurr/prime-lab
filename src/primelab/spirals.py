"""Prime spirals: place 1, 2, 3, ... on a spiral and highlight the primes.

* Ulam (1963): integers on a square spiral. Primes cluster on diagonals,
  because many quadratic polynomials such as 4k^2 + 2k + 41 trace them.
* Sacks (1994): integer k at polar coordinates (sqrt(k), 2*pi*sqrt(k)),
  so perfect squares line up on the positive x-axis.
* Vogel (1979): the sunflower model, k at (sqrt(k), k * golden angle).
  The golden angle 2*pi / phi^2 (about 137.5 degrees) is the "most
  irrational" turn, which is why the seeds pack so evenly.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from primelab.sieve import prime_mask

GOLDEN_RATIO = (1 + np.sqrt(5)) / 2
GOLDEN_ANGLE = 2 * np.pi / GOLDEN_RATIO**2  # = pi * (3 - sqrt(5)) rad


def ulam_coords(n: int) -> tuple[np.ndarray, np.ndarray]:
    """Integer (x, y) coordinates of 1..n on Ulam's square spiral.

    1 sits at the origin, then the walk goes right, up, left, down with
    step lengths 1, 1, 2, 2, 3, 3, ... Index i of the result is number i + 1.
    """
    xs = np.zeros(n, dtype=int)
    ys = np.zeros(n, dtype=int)
    directions = ((1, 0), (0, 1), (-1, 0), (0, -1))
    x = y = 0
    k, step, turn = 1, 1, 0
    while k < n:
        for _ in range(2):  # each step length is used twice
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
    """Cartesian coordinates of 1..n on the Sacks spiral."""
    k = np.arange(1, n + 1)
    r = np.sqrt(k)
    theta = 2 * np.pi * r
    return r * np.cos(theta), r * np.sin(theta)


def vogel_coords(n: int, angle: float = GOLDEN_ANGLE) -> tuple[np.ndarray, np.ndarray]:
    """Cartesian coordinates of 1..n on Vogel's sunflower spiral."""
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
    """Scatter the numbers 1..len(x) and highlight the primes.

    The default dark palette makes the primes look like stars.
    """
    n = len(x)
    is_p = prime_mask(n)[1:]  # index i <-> number i + 1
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
