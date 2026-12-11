import ownmath

def test_add():
    assert ownmath.add(2, 3) == 5
    assert ownmath.add(-1, 1) == 0
    assert ownmath.add(0, 0) == 0   
def test_subtract():
    assert ownmath.subtract(5, 3) == 2
    assert ownmath.subtract(0, 5) == -5
    assert ownmath.subtract(-1, -1) == 0
def test_mul():
    assert ownmath.mul(4, 3) == 12
    assert ownmath.mul(-1, 5) == -5
    assert ownmath.mul(0, 10) == 0
def test_div():
    assert ownmath.div(8, 2) == 4
    assert ownmath.div(-6, 3) == -2
    assert ownmath.div(0, 5) == 0
def test_pow():
    assert ownmath.pow(2, 3) == 8
    assert ownmath.pow(5, 0) == 1
    assert ownmath.pow(-2, 3) == -8
def test_mod():
    assert ownmath.mod(8, 3) == 2
    assert ownmath.mod(10, 5) == 0
    assert ownmath.mod(-7, 3) == 2
def test_floor_div():
    assert ownmath.floor_div(8, 3) == 2
    assert ownmath.floor_div(-7, 3) == -3
    assert ownmath.floor_div(10, 5) == 2
def test_square():
    assert ownmath.square(4) == 16
    assert ownmath.square(-3) == 9
    assert ownmath.square(0) == 0
def test_cube():
    assert ownmath.cube(3) == 27
    assert ownmath.cube(-2) == -8
    assert ownmath.cube(0) == 0
def test_sqrt():
    assert ownmath.sqrt(25) == 5
    assert ownmath.sqrt(0.25) == 0.5
    assert ownmath.sqrt(0) == 0
def test_factorial():
    assert ownmath.factorial(5) == 120
    assert ownmath.factorial(0) == 1
    assert ownmath.factorial(1) == 1
def test_is_prime():
    assert ownmath.is_prime(17) is True
    assert ownmath.is_prime(1) is False
    assert ownmath.is_prime(2) is True
def test_gcd():
    assert ownmath.gcd(12, 18) == 6
    assert ownmath.gcd(-12, 18) == 6
    assert ownmath.gcd(0, 5) == 5
def test_lcm():
    assert ownmath.lcm(12, 18) == 36
    assert ownmath.lcm(-12, 18) == 36
    assert ownmath.lcm(0, 5) == 0
def test_absolute():
    assert ownmath.absolute(-5) == 5
    assert ownmath.absolute(5) == 5
    assert ownmath.absolute(0) == 0
def test_floor():
    assert ownmath.floor(-3.7) == -4
    assert ownmath.floor(3.7) == 3
    assert ownmath.floor(0) == 0
def test_ceiling():
    assert ownmath.ceiling(-3.7) == -3
    assert ownmath.ceiling(3.7) == 4
    assert ownmath.ceiling(0) == 0
def test_round_number():
    assert ownmath.round_number(2.5) == 3
    assert ownmath.round_number(-2.5) == -3
    assert ownmath.round_number(0) == 0
def test_logarithm():
    assert ownmath.logarithm(8, 2) == 3
    assert ownmath.logarithm(10, 2) == 3.3219280949
    assert ownmath.logarithm(0.25, 2) == -2
    assert ownmath.logarithm(8, 0.5) == -3
def test_errors():
    import pytest
    with pytest.raises(ZeroDivisionError):
        ownmath.div(1, 0)
    with pytest.raises(ValueError):
        ownmath.sqrt(-1)
    with pytest.raises(ValueError):
        ownmath.factorial(-1)
    with pytest.raises(ValueError):
        ownmath.logarithm(10, 1)
def test_all():
    test_add()
    test_subtract()
    test_mul()
    test_div()
    test_pow()
    test_mod()
    test_floor_div()
    test_square()
    test_cube()
    test_sqrt()
    test_factorial()
    test_is_prime()
    test_gcd()
    test_lcm()
    test_absolute()
    test_floor()
    test_ceiling()
    test_round_number()
    test_logarithm()
    test_errors()

if __name__ == "__main__":
    test_all()
    print("All tests passed!")