"""
CPU Usage Area Calculator — Core Numerical Integration Module

Implements the Trapezoidal Rule and Simpson's 1/3 Rule manually
(without scipy) for estimating total CPU resource consumption.

Utilized by the FastAPI backend to calculate integration values.
"""

import numpy as np


# ---------------------------------------------------------------------------
# Numerical Integration Functions
# ---------------------------------------------------------------------------

def trapezoidal_rule(y, h):
    """
    Trapezoidal Rule:
        Area = (h/2) * [y0 + 2(y1 + y2 + ... + y_{n-1}) + yn]
    """
    n = len(y) - 1
    area = y[0] + y[n]
    for i in range(1, n):
        area += 2 * y[i]
    return (h / 2) * area


def simpsons_one_third_rule(y, h):
    """
    Simpson's 1/3 Rule:
        Area = (h/3) * [y0 + 4*(sum of odd-index y) + 2*(sum of even-index y) + yn]

    Requires an even number of intervals (odd number of data points).
    """
    n = len(y) - 1
    if n % 2 != 0:
        raise ValueError(
            "Simpson's 1/3 rule requires an even number of intervals "
            "(odd number of points)."
        )

    area = y[0] + y[n]
    for i in range(1, n):
        if i % 2 == 1:
            area += 4 * y[i]   # odd indices
        else:
            area += 2 * y[i]   # even indices

    return (h / 3) * area


def simple_average_area(y, total_time):
    """Plain average × total time — the naïve baseline."""
    return float(np.mean(y) * total_time)


# ---------------------------------------------------------------------------
# Synthetic Data Generator
# ---------------------------------------------------------------------------

def generate_synthetic_data(n_points=11):
    """
    Return (x, y) arrays that look like realistic CPU spikes.
    n_points must be odd so Simpson's Rule can be applied.
    """
    if n_points % 2 == 0:
        n_points += 1  # ensure odd

    x = np.arange(0, n_points, 1, dtype=float)

    # Mix of sine waves + noise to mimic bursty CPU load
    rng = np.random.default_rng(seed=42)
    base = 40 + 30 * np.sin(2 * np.pi * x / (n_points - 1))
    spikes = rng.normal(0, 10, size=n_points)
    y = np.clip(base + spikes, 0, 100)

    return x, y


