"""Logarithms approximated using binary search and exponentiation."""

# Normalize edge cases and bases before approximating the logarithmic value.


def logarithm(x, base, iterations=60):
    """
    Approximate log_base(x) without importing a mathematics library.

    The result is approximate. x must be positive; base must be positive
    and different from 1.
    """
    if x <= 0:
        raise ValueError("logarithm input must be positive")
    if base <= 0 or base == 1:
        raise ValueError("logarithm base must be positive and different from 1")
    if iterations < 1:
        raise ValueError("iterations must be at least 1")

    if base < 1:
        return logarithm(1 / x, 1 / base, iterations)

    if x < 1:
        return -logarithm(1 / x, base, iterations)

    whole = 0
    while x >= base:
        x /= base
        whole += 1

    low = 0.0
    high = 1.0
    for _ in range(iterations):
        middle = (low + high) / 2
        if base ** middle < x:
            low = middle
        else:
            high = middle

    return whole + (low + high) / 2
