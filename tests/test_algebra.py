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


if __name__ == "__main__":
    test_all()
    print("All tests passed!")