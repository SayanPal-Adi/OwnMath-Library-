"""Tests for algebraic operations and linear equations."""

import pytest

from ownmath.algebra import cube, linear_solve, square, sqrt


def test_square():
    assert square(4) == 16
    assert square(-3) == 9
    assert square(0) == 0


def test_cube():
    assert cube(3) == 27
    assert cube(-2) == -8
    assert cube(0) == 0


def test_sqrt():
    assert sqrt(25) == pytest.approx(5)
    assert sqrt(0.25) == pytest.approx(0.5)
    assert sqrt(0) == 0


def test_sqrt_rejects_negative_input():
    with pytest.raises(ValueError, match="not real"):
        sqrt(-1)


def test_sqrt_rejects_non_positive_tolerance():
    with pytest.raises(ValueError, match="tolerance"):
        sqrt(4, tolerance=0)


def test_linear_solve():
    assert linear_solve(2, -8) == 4
    assert linear_solve(-3, 6) == 2


def test_linear_solve_with_infinite_solutions():
    assert linear_solve(0, 0) is None


def test_linear_solve_with_no_solution():
    with pytest.raises(ValueError, match="no solution"):
        linear_solve(0, 5)