"""Tests for basic arithmetic operations and division edge cases."""

import pytest

from ownmath.arithmetic import add, div, floor_div, mod, mul, pow, subtract


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5

def test_mul():
    assert mul(4, 3) == 12
    assert mul(-1, 5) == -5
    assert mul(0, 10) == 0

def test_div():
    assert div(8, 2) == 4
    assert div(-6, 3) == -2

def test_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        div(1, 0)

def test_power():
    assert pow(2, 3) == 8
    assert pow(5, 0) == 1

def test_mod():
    assert mod(8, 3) == 2
    assert mod(10, 5) == 0

def test_mod_by_zero():
    with pytest.raises(ZeroDivisionError):
        mod(1, 0)

def test_floor_div():
    assert floor_div(8, 3) == 2
    assert floor_div(-7, 3) == -3

def test_floor_div_by_zero():
    with pytest.raises(ZeroDivisionError):
        floor_div(1, 0)