"""Focused tests for every public OwnMath function."""

import pytest

import ownmath


# Arithmetic

def test_add():
    assert ownmath.add(10, 20) == 30


def test_subtract():
    assert ownmath.subtract(20, 10) == 10


def test_multiply():
    assert ownmath.mul(5, 4) == 20


def test_divide():
    assert ownmath.div(20, 4) == 5.0


def test_power():
    assert ownmath.pow(2, 10) == 1024


def test_modulo():
    assert ownmath.mod(10, 3) == 1


def test_floor_division():
    assert ownmath.floor_div(10, 3) == 3


# Algebra

def test_square():
    assert ownmath.square(5) == 25


def test_cube():
    assert ownmath.cube(3) == 27


def test_square_root():
    assert ownmath.sqrt(25) == pytest.approx(5.0)
    assert ownmath.sqrt(0.25) == pytest.approx(0.5)


def test_linear_solve():
    assert ownmath.linear_solve(2, -8) == 4.0
    assert ownmath.linear_solve(0, 0) is None
    with pytest.raises(ValueError):
        ownmath.linear_solve(0, 5)


# Number theory

def test_factorial():
    assert ownmath.factorial(0) == 1
    assert ownmath.factorial(5) == 120


def test_is_prime():
    assert ownmath.is_prime(17)
    assert not ownmath.is_prime(1)
    assert not ownmath.is_prime(18)


def test_gcd():
    assert ownmath.gcd(12, 18) == 6
    assert ownmath.gcd(-12, 18) == 6


def test_lcm():
    assert ownmath.lcm(12, 18) == 36
    assert ownmath.lcm(-12, 18) == 36
    assert ownmath.lcm(0, 5) == 0


# Rounding

def test_absolute():
    assert ownmath.absolute(-25) == 25


def test_floor():
    assert ownmath.floor(-3.7) == -4


def test_ceiling():
    assert ownmath.ceiling(-3.7) == -3


def test_round_number():
    assert ownmath.round_number(3.7) == 4
    assert ownmath.round_number(2.5) == 3
    assert ownmath.round_number(-2.5) == -3


# Logarithms

def test_logarithm():
    assert ownmath.logarithm(8, 2) == pytest.approx(3.0, abs=1e-10)
    assert ownmath.logarithm(10, 10) == pytest.approx(1.0, abs=1e-10)
    assert ownmath.logarithm(0.25, 2) == pytest.approx(-2.0, abs=1e-10)


# Trigonometry

def test_sine():
    assert ownmath.sin(ownmath.PI / 2) == pytest.approx(1.0, abs=1e-10)


def test_cosine():
    assert ownmath.cos(ownmath.PI) == pytest.approx(-1.0, abs=1e-10)


def test_tangent():
    assert ownmath.tan(ownmath.PI / 4) == pytest.approx(1.0, abs=1e-10)


def test_inverse_trigonometry():
    assert ownmath.asin(1) == pytest.approx(ownmath.PI / 2, abs=1e-10)
    assert ownmath.acos(1) == pytest.approx(0.0, abs=1e-10)
    assert ownmath.atan(1) == pytest.approx(ownmath.PI / 4, abs=1e-10)


# Quadratic equations

def test_discriminant():
    assert ownmath.discriminant(1, -5, 6) == 1


def test_solve_quadratic():
    assert ownmath.solve_quadratic(1, -5, 6) == (3.0, 2.0)
    assert ownmath.solve_quadratic(1, 2, 1) == (-1.0,)


# Error handling

def test_arithmetic_errors():
    with pytest.raises(ZeroDivisionError):
        ownmath.div(10, 0)
    with pytest.raises(ZeroDivisionError):
        ownmath.mod(10, 0)
    with pytest.raises(ZeroDivisionError):
        ownmath.floor_div(10, 0)


def test_algebra_errors():
    with pytest.raises(ValueError):
        ownmath.sqrt(-1)


def test_number_theory_errors():
    with pytest.raises(ValueError):
        ownmath.factorial(-1)


def test_logarithm_errors():
    with pytest.raises(ValueError):
        ownmath.logarithm(10, 1)
    with pytest.raises(ValueError):
        ownmath.logarithm(-10, 2)


@pytest.mark.parametrize("function", [ownmath.asin, ownmath.acos])
def test_inverse_trigonometry_errors(function):
    with pytest.raises(ValueError):
        function(2)


def test_quadratic_errors():
    with pytest.raises(ValueError):
        ownmath.discriminant(0, 2, 1)
    with pytest.raises(ValueError):
        ownmath.solve_quadratic(1, 0, 1)
