"""Integer number-theory functions."""

# Integer-valued floats are accepted for convenience, then converted explicitly.


def _is_integer(value):
    return isinstance(value, int) or (
        isinstance(value, float) and value == int(value)
    )


def factorial(n):
    if not _is_integer(n) or n < 0:
        raise ValueError("factorial requires a non-negative integer")

    result = 1
    for value in range(2, int(n) + 1):
        result *= value
    return result


def is_prime(n):
    if not _is_integer(n) or n <= 1:
        return False

    n = int(n)
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def gcd(a, b):
    if not _is_integer(a) or not _is_integer(b):
        raise TypeError("gcd requires integer arguments")

    a = int(a)
    b = int(b)
    if a < 0:
        a = -a
    if b < 0:
        b = -b

    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    if not _is_integer(a) or not _is_integer(b):
        raise TypeError("lcm requires integer arguments")
    if a == 0 or b == 0:
        return 0

    result = (int(a) // gcd(a, b)) * int(b)
    return -result if result < 0 else result
