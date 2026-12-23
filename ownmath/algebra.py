"""Elementary algebraic operations."""

# Newton's method is used for square roots; linear equations are solved directly.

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


def linear_solve(a, b):
    """Solve a*x + b = 0.

    Return the unique solution, ``None`` for infinitely many solutions,
    or raise ``ValueError`` when no solution exists.
    """
    if a != 0:
        return -b / a
    if b == 0:
        return None
    raise ValueError("Linear equation has no solution")
