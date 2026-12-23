"""
OwnMath - Trigonometry Module

Implements trigonometric and inverse trigonometric
functions without external mathematical libraries.
"""

# Mathematical constants
PI = 3.1415926535897932384626433832795028841971
HALF_PI = PI / 2
TAU = 2 * PI

# Numerical precision
TOLERANCE = 1e-15
MAX_ITERATIONS = 100


def _absolute(x):
    """Calculate absolute value without using abs()."""
    return -x if x < 0 else x


def _validate_real(x):
    """Validate a real, finite numerical input."""
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        raise TypeError("Input must be an integer or float.")

    x = float(x)

    if x != x or x == float("inf") or x == -float("inf"):
        raise ValueError("Input must be finite.")

    return x


def _reduce_angle(x):
    """Reduce an angle to the interval [-PI, PI]."""
    return (x + PI) % TAU - PI


def sin(x):
    """
    Calculate sine using the Taylor series.

    Input: Angle in radians.
    """
    x = _reduce_angle(_validate_real(x))

    term = x
    result = x
    n = 1

    while n <= MAX_ITERATIONS:
        term *= -(x * x) / ((2 * n) * (2 * n + 1))
        result += term

        if _absolute(term) < TOLERANCE:
            break

        n += 1

    return result


def cos(x):
    """
    Calculate cosine using the Taylor series.

    Input: Angle in radians.
    """
    x = _reduce_angle(_validate_real(x))

    term = 1.0
    result = 1.0
    n = 1

    while n <= MAX_ITERATIONS:
        term *= -(x * x) / ((2 * n - 1) * (2 * n))
        result += term

        if _absolute(term) < TOLERANCE:
            break

        n += 1

    return result


def tan(x):
    """
    Calculate tangent using sin(x) / cos(x).

    Input: Angle in radians.
    """
    x = _validate_real(x)

    sine = sin(x)
    cosine = cos(x)

    if _absolute(cosine) < TOLERANCE:
        raise ValueError("Tangent is undefined at this angle.")

    return sine / cosine


def asin(x):
    """
    Calculate inverse sine using binary search.

    Domain: [-1, 1]
    Range: [-PI/2, PI/2]
    """
    x = _validate_real(x)

    if x < -1 or x > 1:
        raise ValueError("asin input must be between -1 and 1.")

    if x == 1:
        return HALF_PI

    if x == -1:
        return -HALF_PI

    low = -HALF_PI
    high = HALF_PI

    for _ in range(MAX_ITERATIONS):
        mid = (low + high) / 2
        value = sin(mid)

        if _absolute(value - x) < TOLERANCE:
            return mid

        if value < x:
            low = mid
        else:
            high = mid

    return (low + high) / 2


def acos(x):
    """
    Calculate inverse cosine using inverse sine.

    Domain: [-1, 1]
    Range: [0, PI]
    """
    return HALF_PI - asin(x)


def atan(x):
    """
    Calculate inverse tangent using binary search.

    Domain: all finite real numbers.
    Range: (-PI/2, PI/2)
    """
    x = _validate_real(x)

    if x == 0:
        return 0.0

    sign = -1 if x < 0 else 1
    target = _absolute(x)

    low = 0.0
    high = HALF_PI

    for _ in range(MAX_ITERATIONS):
        mid = (low + high) / 2

        value = sin(mid) / cos(mid)

        if _absolute(value - target) < TOLERANCE:
            return sign * mid

        if value < target:
            low = mid
        else:
            high = mid

    return sign * ((low + high) / 2)

# Validate and normalize numerical inputs before any trigonometric calculation.
