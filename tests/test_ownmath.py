"""Integration tests for the public OwnMath package API."""

import unittest
import ownmath


class TestOwnMath(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(ownmath.add(2, 3), 5)
        self.assertEqual(ownmath.subtract(8, 3), 5)
        self.assertEqual(ownmath.mul(4, 3), 12)
        self.assertEqual(ownmath.div(8, 2), 4)
        self.assertEqual(ownmath.pow(2, 3), 8)
        self.assertEqual(ownmath.mod(8, 3), 2)
        self.assertEqual(ownmath.floor_div(8, 3), 2)

    def test_algebra(self):
        self.assertEqual(ownmath.square(4), 16)
        self.assertEqual(ownmath.cube(3), 27)
        self.assertAlmostEqual(ownmath.sqrt(25), 5)
        self.assertAlmostEqual(ownmath.sqrt(0.25), 0.5)

    def test_number_theory(self):
        self.assertEqual(ownmath.factorial(5), 120)
        self.assertTrue(ownmath.is_prime(17))
        self.assertFalse(ownmath.is_prime(1))
        self.assertEqual(ownmath.gcd(12, 18), 6)
        self.assertEqual(ownmath.gcd(-12, 18), 6)
        self.assertEqual(ownmath.lcm(12, 18), 36)
        self.assertEqual(ownmath.lcm(-12, 18), 36)
        self.assertEqual(ownmath.lcm(0, 5), 0)

    def test_rounding(self):
        self.assertEqual(ownmath.absolute(-5), 5)
        self.assertEqual(ownmath.floor(-3.7), -4)
        self.assertEqual(ownmath.ceiling(-3.7), -3)
        self.assertEqual(ownmath.round_number(2.5), 3)
        self.assertEqual(ownmath.round_number(-2.5), -3)

    def test_logarithm(self):
        self.assertAlmostEqual(ownmath.logarithm(8, 2), 3, places=10)
        self.assertAlmostEqual(ownmath.logarithm(10, 2), 3.3219280949, places=8)
        self.assertAlmostEqual(ownmath.logarithm(0.25, 2), -2, places=10)
        self.assertAlmostEqual(ownmath.logarithm(8, 0.5), -3, places=10)

    def test_errors(self):
        with self.assertRaises(ZeroDivisionError):
            ownmath.div(1, 0)
        with self.assertRaises(ValueError):
            ownmath.sqrt(-1)
        with self.assertRaises(ValueError):
            ownmath.factorial(-1)
        with self.assertRaises(ValueError):
            ownmath.logarithm(10, 1)


def test_package_exports_functions():
    assert ownmath.add(2, 3) == 5
    assert ownmath.sqrt(16) == 4
    assert ownmath.factorial(5) == 120
    assert ownmath.logarithm(8, 2) == 3


if __name__ == "__main__":
    unittest.main()
