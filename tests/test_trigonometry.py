"""Tests for trigonometric functions and inverse trigonometric functions."""

import pytest

from ownmath.trigonometry import PI, acos, asin, atan, cos, sin, tan

def test_sin():
    assert sin(0) == pytest.approx(0, abs=1e-10)
    assert sin(PI / 2) == pytest.approx(1, abs=1e-10)
    assert sin(PI) == pytest.approx(0, abs=1e-10)

def test_cos():
    assert cos(0) == pytest.approx(1, abs=1e-10)
    assert cos(PI / 2) == pytest.approx(0, abs=1e-10)
    assert cos(PI) == pytest.approx(-1, abs=1e-10)

def test_tan():
    assert tan(0) == pytest.approx(0, abs=1e-10)
    assert tan(PI / 4) == pytest.approx(1, abs=1e-10)

def test_asin():
    assert asin(0) == pytest.approx(0, abs=1e-10)
    assert asin(1) == pytest.approx(PI / 2, abs=1e-10)
    assert asin(-1) == pytest.approx(-PI / 2, abs=1e-10)

def test_acos():
    assert acos(1) == pytest.approx(0, abs=1e-10)
    assert acos(0) == pytest.approx(PI / 2, abs=1e-10)

def test_atan():
    assert atan(0) == pytest.approx(0, abs=1e-10)
    assert atan(1) == pytest.approx(PI / 4, abs=1e-10)

@pytest.mark.parametrize("function", [asin, acos])
def test_inverse_trigonometry_rejects_out_of_range_input(function):
    with pytest.raises(ValueError):
        function(2)

def test_tangent_rejects_undefined_angle():
    with pytest.raises(ValueError):
        tan(PI / 2)

@pytest.mark.parametrize("function", [sin, cos, tan, asin, acos, atan])
def test_trigonometry_rejects_non_real_inputs(function):
    with pytest.raises(TypeError):
        function("1")