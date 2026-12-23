"""Basic arithmetic operations implemented with Python operators."""

# Each operation validates only the division cases that require a denominator.


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return x / y


def pow(x, y):
    return x ** y


def mod(x, y):
    if y == 0:
        raise ZeroDivisionError("Modulo by zero")
    return x % y


def floor_div(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return x // y
