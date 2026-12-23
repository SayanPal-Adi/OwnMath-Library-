"""Interactive-style examples for the OwnMath public API."""

import ownmath

# Basic arithmetic examples
print("OWNMATH TEST")

print("Addition:", ownmath.add(10, 20))
print("Subtraction:", ownmath.subtract(20, 10))
print("Multiplication:", ownmath.mul(5, 4))
print("Division:", ownmath.div(20, 4))

# Advanced arithmetic examples
print("Square:", ownmath.square(5))
print("Cube:", ownmath.cube(3))
print("Square Root:", ownmath.sqrt(25))

print("Factorial:", ownmath.factorial(5))
print("Prime:", ownmath.is_prime(17))

print("GCD:", ownmath.gcd(12, 18))
print("LCM:", ownmath.lcm(12, 18))

print("Absolute:", ownmath.absolute(-25))
print("Logarithm:", ownmath.logarithm(10, 2))

print("Floor:", ownmath.floor(-3.7))
print("Ceiling:", ownmath.ceiling(-3.7))
print("Round:", ownmath.round_number(3.7))

# Trigonometric examples
print("Sine:", ownmath.sin(ownmath.PI / 2))
print("Cosine:", ownmath.cos(ownmath.PI / 2))
print("Tangent:", ownmath.tan(ownmath.PI / 4))

print("Inverse Sine:", ownmath.asin(1))
print("Inverse Cosine:", ownmath.acos(1))
print("Inverse Tangent:", ownmath.atan(1))

# Algebra examples
print("Linear Solution:", ownmath.linear_solve(2, -8))