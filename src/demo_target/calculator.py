from __future__ import annotations


def divide(dividend: float, divisor: float) -> float:
    """Return dividend divided by a non-zero divisor."""

    if divisor == 0:
        raise ValueError("divisor must not be zero")
    return dividend / divisor
