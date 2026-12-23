"""Tests for logarithmic approximations and invalid inputs."""

import pytest

from ownmath.logarithms import logarithm

def test_logarithm():
    assert logarithm(8, 2) == pytest.approx(3, abs=1e-10)
    assert logarithm(10, 2) == pytest.approx(3.3219280949, abs=1e-8)
    assert logarithm(0.25, 2) == pytest.approx(-2, abs=1e-10)
    assert logarithm(8, 0.5) == pytest.approx(-3, abs=1e-10)

@pytest.mark.parametrize("x, base", [(0, 2), (-1, 2), (10, 1), (10, 0)])
def test_logarithm_rejects_invalid_arguments(x, base):
    with pytest.raises(ValueError):
        logarithm(x, base)

def test_logarithm_rejects_invalid_iterations():
    with pytest.raises(ValueError, match="iterations"):
        logarithm(10, 2, iterations=0)