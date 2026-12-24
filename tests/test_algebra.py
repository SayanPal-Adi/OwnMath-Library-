
"""Tests for algebraic operations and linear equations."""

import pytest

from ownmath.algebra import cube, linear_solve, square, sqrt


# ==========================================
# SQUARE
# ==========================================

def test_square():
    assert square(4) == 16
    assert square(-3) == 9
    assert square(0) == 0


# ==========================================
# CUBE
# ==========================================

def test_cube():
    assert cube(3) == 27
    assert cube(-2) == -8
    assert cube(0) == 0


# ==========================================
# SQUARE ROOT
# ==========================================

def test_sqrt():
    assert sqrt(25) == pytest.approx(5)
    assert sqrt(0.25) == pytest.approx(0.5)
    assert sqrt(0) == 0


def test_sqrt_irrational_number():
    assert sqrt(2) == pytest.approx(1.414213562373095, rel=1e-12)


def test_sqrt_very_small_number():
    assert sqrt(1e-30) == pytest.approx(1e-15, rel=1e-12)


def test_sqrt_very_large_number():
    assert sqrt(1e30) == pytest.approx(1e15, rel=1e-12)


def test_sqrt_subnormal_number():
    assert sqrt(5e-324) == pytest.approx(
        2.222758749e-162, rel=1e-9
    )


def test_sqrt_rejects_negative_input():
    with pytest.raises(ValueError, match="not real"):
        sqrt(-1)


def test_sqrt_rejects_non_positive_tolerance():
    with pytest.raises(ValueError, match="tolerance"):
        sqrt(4, tolerance=0)


def test_sqrt_rejects_nan():
    with pytest.raises(ValueError):
        sqrt(float("nan"))


def test_sqrt_rejects_infinity():
    with pytest.raises(ValueError):
        sqrt(float("inf"))


def test_sqrt_rejects_negative_infinity():
    with pytest.raises(ValueError):
        sqrt(float("-inf"))


def test_sqrt_rejects_nan_tolerance():
    with pytest.raises(ValueError):
        sqrt(25, tolerance=float("nan"))


# ==========================================
# LINEAR EQUATIONS
# ==========================================

def test_linear_solve():
    assert linear_solve(2, -8) == 4
    assert linear_solve(-3, 6) == 2


def test_linear_solve_with_infinite_solutions():
    assert linear_solve(0, 0) is None


def test_linear_solve_with_no_solution():
    with pytest.raises(ValueError, match="no solution"):
        linear_solve(0, 5)
