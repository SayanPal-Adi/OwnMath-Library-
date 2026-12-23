"""Tests for quadratic discriminants and real-root solutions."""

import pytest

from ownmath.quadratic import discriminant, solve_quadratic


def test_discriminant():
    assert discriminant(1, -5, 6) == 1
    assert discriminant(1, 2, 1) == 0
    assert discriminant(1, 0, 1) == -4

def test_discriminant_rejects_zero_leading_coefficient():
    with pytest.raises(ValueError, match="a must be non-zero"):
        discriminant(0, 2, 1)

def test_solve_quadratic_with_two_real_roots():
    roots = solve_quadratic(1, -5, 6)
    assert roots == pytest.approx((3, 2))


def test_solve_quadratic_with_one_repeated_root():
    roots = solve_quadratic(1, 2, 1)
    assert roots == pytest.approx((-1,))


def test_solve_quadratic_rejects_no_real_roots():
    with pytest.raises(ValueError, match="no real roots"):
        solve_quadratic(1, 0, 1)


def test_solve_quadratic_rejects_zero_leading_coefficient():
    with pytest.raises(ValueError, match="a must be non-zero"):
        solve_quadratic(0, 2, 1)
