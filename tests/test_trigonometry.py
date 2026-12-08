
import unittest

from ownmath.trigonometry import (
    sin, cos, tan, asin, acos, atan, PI
)


class TestTrigonometry(unittest.TestCase):

    def test_sin(self):
        self.assertAlmostEqual(sin(0), 0, places=10)
        self.assertAlmostEqual(sin(PI / 2), 1, places=10)
        self.assertAlmostEqual(sin(PI), 0, places=10)

    def test_cos(self):
        self.assertAlmostEqual(cos(0), 1, places=10)
        self.assertAlmostEqual(cos(PI / 2), 0, places=10)
        self.assertAlmostEqual(cos(PI), -1, places=10)

    def test_tan(self):
        self.assertAlmostEqual(tan(0), 0, places=10)
        self.assertAlmostEqual(tan(PI / 4), 1, places=10)

    def test_inverse_trigonometry(self):
        self.assertAlmostEqual(asin(1), PI / 2, places=10)
        self.assertAlmostEqual(acos(1), 0, places=10)
        self.assertAlmostEqual(atan(1), PI / 4, places=10)

    def test_domain_errors(self):
        with self.assertRaises(ValueError):
            asin(2)

        with self.assertRaises(ValueError):
            acos(-2)

    def test_tangent_undefined(self):
        with self.assertRaises(ValueError):
            tan(PI / 2)


if __name__ == "__main__":
    unittest.main()
