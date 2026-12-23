"""Quadratic equation helpers."""

from .algebra import sqrt


def discriminant(a, b, c):
    """Return b squared minus four times a times c."""
    if a == 0:
        raise ValueError("a must be non-zero")
    return b * b - 4 * a * c


def solve_quadratic(a, b, c):
    """Return the real roots of a*x^2 + b*x + c = 0."""
    value = discriminant(a, b, c)

    if value < 0:
        raise ValueError("Quadratic equation has no real roots")

    # The discriminant is checked before the square root is evaluated.
    square_root = sqrt(value)
    denominator = 2 * a

    root1 = (-b + square_root) / denominator
    root2 = (-b - square_root) / denominator

    if root1 == root2:
        return (root1,)
    return (root1, root2)
