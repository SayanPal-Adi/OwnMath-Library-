"""Tests for factorial, prime, GCD, and LCM operations."""

import pytest

from ownmath.number_theory import factorial, gcd, is_prime, lcm


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120


def test_factorial_rejects_negative_or_non_integer():
    with pytest.raises(ValueError):
        factorial(-1)
    with pytest.raises(ValueError):
        factorial(2.5)


def test_is_prime():
    assert is_prime(2)
    assert is_prime(17)
    assert not is_prime(1)
    assert not is_prime(18)


def test_gcd():
    assert gcd(12, 18) == 6
    assert gcd(-12, 18) == 6
    assert gcd(0, 5) == 5


def test_lcm():
    assert lcm(12, 18) == 36
    assert lcm(-12, 18) == 36
    assert lcm(0, 5) == 0


@pytest.mark.parametrize("function", [gcd, lcm])
def test_number_theory_rejects_non_integer_arguments(function):
    with pytest.raises(TypeError):
        function(2.5, 3)
