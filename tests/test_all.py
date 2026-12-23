"""End-to-end tests covering every exported OwnMath feature."""

import pytest

import ownmath

def test_arithmetic_functions():
    assert ownmath.add(10, 20) == 30
    assert ownmath.subtract(20, 10) == 10
    assert ownmath.mul(5, 4) == 20
    assert ownmath.div(20, 4) == 5
    assert ownmath.pow(2, 3) == 8
    assert ownmath.mod(10, 3) == 1
    assert ownmath.floor_div(10, 3) == 3


def test_arithmetic_errors():
    with pytest.raises(ZeroDivisionError):
        ownmath.div(1, 0)
    with pytest.raises(ZeroDivisionError):
        ownmath.mod(1, 0)
    with pytest.raises(ZeroDivisionError):
        ownmath.floor_div(1, 0)


def test_algebra_functions():
    assert ownmath.square(5) == 25
    assert ownmath.cube(3) == 27
    assert ownmath.sqrt(25) == pytest.approx(5)
    assert ownmath.sqrt(0.25) == pytest.approx(0.5)
    assert ownmath.linear_solve(2, -8) == 4


def test_algebra_errors():
    with pytest.raises(ValueError):
        ownmath.sqrt(-1)


def test_number_theory_functions():
    assert ownmath.factorial(5) == 120
    assert ownmath.is_prime(17)
    assert not ownmath.is_prime(1)
    assert not ownmath.is_prime(18)
    assert ownmath.gcd(12, 18) == 6
    assert ownmath.gcd(-12, 18) == 6
    assert ownmath.lcm(12, 18) == 36
    assert ownmath.lcm(-12, 18) == 36
    assert ownmath.lcm(0, 5) == 0


def test_number_theory_errors():
    with pytest.raises(ValueError):
        ownmath.factorial(-1)


def test_rounding_functions():
    assert ownmath.absolute(-25) == 25
    assert ownmath.floor(-3.7) == -4
    assert ownmath.ceiling(-3.7) == -3
    assert ownmath.round_number(3.7) == 4
    assert ownmath.round_number(2.5) == 3
    assert ownmath.round_number(-2.5) == -3


def test_logarithm_functions():
    assert ownmath.logarithm(8, 2) == pytest.approx(3, abs=1e-10)
    assert ownmath.logarithm(10, 2) == pytest.approx(3.3219280949, abs=1e-8)
    assert ownmath.logarithm(0.25, 2) == pytest.approx(-2, abs=1e-10)


def test_logarithm_errors():
    with pytest.raises(ValueError):
        ownmath.logarithm(10, 1)
    with pytest.raises(ValueError):
        ownmath.logarithm(-10, 2)


def test_trigonometry_functions():
    assert ownmath.sin(ownmath.PI / 2) == pytest.approx(1, abs=1e-10)
    assert ownmath.cos(ownmath.PI) == pytest.approx(-1, abs=1e-10)
    assert ownmath.tan(ownmath.PI / 4) == pytest.approx(1, abs=1e-10)
    assert ownmath.asin(1) == pytest.approx(ownmath.PI / 2, abs=1e-10)
    assert ownmath.acos(1) == pytest.approx(0, abs=1e-10)
    assert ownmath.atan(1) == pytest.approx(ownmath.PI / 4, abs=1e-10)


@pytest.mark.parametrize("function", [ownmath.asin, ownmath.acos])
def test_inverse_trigonometry_rejects_out_of_range_input(function):
    with pytest.raises(ValueError):
        function(2)


def test_tangent_rejects_undefined_angle():
    with pytest.raises(ValueError):
        ownmath.tan(ownmath.PI / 2)


def test_package_exports():
    assert "add" in ownmath.__all__
    assert "sqrt" in ownmath.__all__
    assert "factorial" in ownmath.__all__
    assert "logarithm" in ownmath.__all__
