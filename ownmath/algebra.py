"""Elementary algebraic operations."""

# Newton's method is used for square roots; linear equations are solved directly.

from .rounding import absolute


def square(x):
    return x * x


def cube(x):
    return x * x * x


# def sqrt(x, tolerance=1e-12):
#     """Approximate the non-negative square root using Newton's method."""
#     if x < 0:
#         raise ValueError("Square root is not real for negative numbers")
#     if tolerance <= 0:
#         raise ValueError("tolerance must be positive")
#     if x == 0:
#         return 0

#     guess = x if x >= 1 else 1
#     while True:
#         next_guess = (guess + x / guess) / 2
#         if absolute(next_guess - guess) <= tolerance:
#             return next_guess
#         guess = next_guess


def sqrt(x, tolerance=1e-12):
    """
    Calculate square root using Newton's Method.
    Does not use the math module.
    """

    # Input validation
    if not isinstance(x, (int, float)):
        raise TypeError("x must be a real number")

    if not isinstance(tolerance, (int, float)):
        raise TypeError("tolerance must be a real number")

    # Reject NaN and infinity
    if x != x or x == float("inf") or x == float("-inf"):
        raise ValueError("x must be finite")

    if tolerance != tolerance or tolerance <= 0:
        raise ValueError("tolerance must be positive and finite")

    if tolerance == float("inf"):
        raise ValueError("tolerance must be finite")

    if x < 0:
        raise ValueError("Square root is not defined for negative numbers")

    if x == 0:
        return 0.0

    # Initial approximation
    guess = float(x) if x >= 1 else 1.0

    # Newton's Method
    while True:
        next_guess = (guess + x / guess) / 2

        # Relative convergence
        relative_error = abs(next_guess - guess) / max(
            abs(next_guess), abs(guess)
        )

        if relative_error <= tolerance:
            return next_guess

        # Floating-point precision limit
        if next_guess == guess:
            return guess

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
