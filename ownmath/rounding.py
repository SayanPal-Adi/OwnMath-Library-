"""Absolute-value and integer-rounding operations."""

# Rounding halfway values away from zero keeps negative values symmetric.


def absolute(x):
    return -x if x < 0 else x


def floor(x):
    result = int(x)
    if x < result:
        result -= 1
    return result


def ceiling(x):
    result = int(x)
    if x > result:
        result += 1
    return result


def round_number(x):
    """Round to nearest integer; halfway cases are rounded away from zero."""
    if x >= 0:
        return floor(x + 0.5)
    return ceiling(x - 0.5)
