"""Tests for absolute values, floor, ceiling, and rounding."""

from ownmath.rounding import absolute, ceiling, floor, round_number


def test_absolute():
    assert absolute(-5) == 5
    assert absolute(5) == 5
    assert absolute(0) == 0


def test_floor():
    assert floor(-3.7) == -4
    assert floor(3.7) == 3
    assert floor(0) == 0


def test_ceiling():
    assert ceiling(-3.7) == -3
    assert ceiling(3.7) == 4
    assert ceiling(0) == 0


def test_round_number():
    assert round_number(2.5) == 3
    assert round_number(-2.5) == -3
    assert round_number(2.49) == 2
    assert round_number(-2.49) == -2
