import matplotlib

matplotlib.use("Agg")

import numpy as np  # noqa: E402

from primelab import plot_spiral, sacks_coords, ulam_coords, vogel_coords  # noqa: E402
from primelab.spirals import GOLDEN_ANGLE  # noqa: E402


def test_ulam_first_positions():
    xs, ys = ulam_coords(10)
    expected = [(0, 0), (1, 0), (1, 1), (0, 1), (-1, 1),
                (-1, 0), (-1, -1), (0, -1), (1, -1), (2, -1)]
    assert list(zip(xs.tolist(), ys.tolist())) == expected


def test_ulam_odd_squares_on_diagonal():
    # (2m+1)^2 sits at (m, -m), the lower-right corner of each ring
    xs, ys = ulam_coords(121)
    for m in range(1, 6):
        k = (2 * m + 1) ** 2
        assert (xs[k - 1], ys[k - 1]) == (m, -m)


def test_ulam_positions_are_unique():
    xs, ys = ulam_coords(1_000)
    assert len(set(zip(xs.tolist(), ys.tolist()))) == 1_000


def test_sacks_squares_on_positive_axis():
    x, y = sacks_coords(100)
    squares = np.array([k * k for k in range(1, 11)]) - 1
    assert np.allclose(y[squares], 0, atol=1e-9)
    assert np.all(x[squares] > 0)


def test_golden_angle_value():
    assert np.isclose(np.degrees(GOLDEN_ANGLE), 137.5077640500378)


def test_vogel_radius_is_sqrt_k():
    x, y = vogel_coords(50)
    assert np.allclose(np.hypot(x, y), np.sqrt(np.arange(1, 51)))


def test_plot_spiral_runs():
    ax = plot_spiral(*ulam_coords(200), title="test")
    assert ax.get_title() == "test"
