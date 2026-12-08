"""Elementary algebraic operations."""

from .rounding import absolute


def square(x):
    return x * x


def cube(x):
    return x * x * x


def sqrt(x, tolerance=1e-12):
    """Approximate the non-negative square root using Newton's method."""
    if x < 0:
        raise ValueError("Square root is not real for negative numbers")
    if tolerance <= 0:
        raise ValueError("tolerance must be positive")
    if x == 0:
        return 0

    guess = x if x >= 1 else 1
    while True:
        next_guess = (guess + x / guess) / 2
        if absolute(next_guess - guess) <= tolerance:
            return next_guess
        guess = next_guess
