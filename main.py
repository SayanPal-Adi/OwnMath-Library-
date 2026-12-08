"""Quick demonstration of OwnMath."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ownmath

print("OwnMath demonstration")
print("Addition:", ownmath.add(10, 20))
print("Square root:", ownmath.sqrt(25))
print("Factorial:", ownmath.factorial(5))
print("Is 17 prime?", ownmath.is_prime(17))
print("GCD:", ownmath.gcd(12, 18))
print("LCM:", ownmath.lcm(12, 18))
print("log base 2 of 10:", ownmath.logarithm(10, 2))
