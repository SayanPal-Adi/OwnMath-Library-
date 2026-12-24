'''
OwnMath - Python Mathematics Library
Version: 1.0.0

Demonstrates all publicly available functions
provided by the OwnMath package.
'''

import ownmath


# ==========================================
# HELPER FUNCTION
# ==========================================

def display(title, function, *args):
    """Execute a function and display its result."""
    try:
        result = function(*args)
        print(f"{title:<30} : {result}")
    except Exception as error:
        print(f"{title:<30} : ERROR - {error}")


# ==========================================
# 1. ARITHMETIC OPERATIONS
# ==========================================

def arithmetic_demo():
    print("\n" + "=" * 50)
    print("1. ARITHMETIC OPERATIONS")
    print("=" * 50)

    display("Addition (10 + 20)", ownmath.add, 10, 20)
    display("Subtraction (20 - 10)", ownmath.subtract, 20, 10)
    display("Multiplication (5 * 4)", ownmath.mul, 5, 4)
    display("Division (20 / 4)", ownmath.div, 20, 4)
    display("Power (2 ** 5)", ownmath.pow, 2, 5)
    display("Modulo (10 % 3)", ownmath.mod, 10, 3)
    display("Floor Division (10 // 3)", ownmath.floor_div, 10, 3)


# ==========================================
# 2. ALGEBRA OPERATIONS
# ==========================================

def algebra_demo():
    print("\n" + "=" * 50)
    print("2. ALGEBRA OPERATIONS")
    print("=" * 50)

    display("Square of 5", ownmath.square, 5)
    display("Cube of 3", ownmath.cube, 3)
    display("Square Root of 25", ownmath.sqrt, 25)

    # Solve linear equation: 2x - 8 = 0
    display("Linear Equation (2x - 8 = 0)",
            ownmath.linear_solve, 2, -8)


# ==========================================
# 3. NUMBER THEORY
# ==========================================

def number_theory_demo():
    print("\n" + "=" * 50)
    print("3. NUMBER THEORY")
    print("=" * 50)

    display("Factorial of 5", ownmath.factorial, 5)
    display("Is 17 Prime?", ownmath.is_prime, 17)
    display("Is 20 Prime?", ownmath.is_prime, 20)
    display("GCD of 12 and 18", ownmath.gcd, 12, 18)
    display("LCM of 12 and 18", ownmath.lcm, 12, 18)


# ==========================================
# 4. ROUNDING OPERATIONS
# ==========================================

def rounding_demo():
    print("\n" + "=" * 50)
    print("4. ROUNDING OPERATIONS")
    print("=" * 50)

    display("Absolute Value of -25",
            ownmath.absolute, -25)

    display("Floor of 3.7",
            ownmath.floor, 3.7)

    display("Ceiling of 3.7",
            ownmath.ceiling, 3.7)

    display("Round 3.7",
            ownmath.round_number, 3.7)

    display("Round 2.5",
            ownmath.round_number, 2.5)

    display("Round -2.5",
            ownmath.round_number, -2.5)


# ==========================================
# 5. LOGARITHMIC OPERATIONS
# ==========================================

def logarithm_demo():
    print("\n" + "=" * 50)
    print("5. LOGARITHMIC OPERATIONS")
    print("=" * 50)

    display("Log base 2 of 8",
            ownmath.logarithm, 8, 2)

    display("Log base 10 of 100",
            ownmath.logarithm, 100, 10)

    display("Log base 2 of 0.25",
            ownmath.logarithm, 0.25, 2)


# ==========================================
# 6. TRIGONOMETRIC OPERATIONS
# ==========================================

def trigonometry_demo():
    print("\n" + "=" * 50)
    print("6. TRIGONOMETRIC OPERATIONS")
    print("=" * 50)

    print("\nMathematical Constants:")
    print("PI       :", ownmath.PI)
    print("HALF_PI  :", ownmath.HALF_PI)
    print("TAU      :", ownmath.TAU)

    angle = ownmath.PI / 4

    print("\nTrigonometric Functions (PI / 4):")

    display("Sine",
            ownmath.sin, angle)

    display("Cosine",
            ownmath.cos, angle)

    display("Tangent",
            ownmath.tan, angle)

    print("\nInverse Trigonometric Functions:")

    display("Inverse Sine of 1",
            ownmath.asin, 1)

    display("Inverse Cosine of 1",
            ownmath.acos, 1)

    display("Inverse Tangent of 1",
            ownmath.atan, 1)


# ==========================================
# 7. QUADRATIC EQUATIONS
# ==========================================

def quadratic_demo():
    print("\n" + "=" * 50)
    print("7. QUADRATIC EQUATIONS")
    print("=" * 50)

    # Equation: x^2 - 5x + 6 = 0
    a, b, c = 1, -5, 6

    print(f"Equation: {a}x² + ({b})x + ({c}) = 0")

    display("Discriminant",
            ownmath.discriminant, a, b, c)

    display("Quadratic Roots",
            ownmath.solve_quadratic, a, b, c)


# ==========================================
# 8. ERROR HANDLING DEMONSTRATION
# ==========================================

def error_handling_demo():
    print("\n" + "=" * 50)
    print("8. ERROR HANDLING")
    print("=" * 50)

    display("Division by zero",
            ownmath.div, 10, 0)

    display("Square root of -25",
            ownmath.sqrt, -25)

    display("Factorial of -5",
            ownmath.factorial, -5)

    display("Logarithm of -10",
            ownmath.logarithm, -10, 2)

    display("Quadratic with no real roots",
            ownmath.solve_quadratic, 1, 0, 1)


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():
    print("=" * 50)
    print("             WELCOME TO OWNMATH")
    print("       Python Mathematics Library")
    print("=" * 50)

    print("\nPackage Version:", ownmath.__version__)

    arithmetic_demo()
    algebra_demo()
    number_theory_demo()
    rounding_demo()
    logarithm_demo()
    trigonometry_demo()
    quadratic_demo()
    error_handling_demo()

    print("\n" + "=" * 50)
    print("       OWNMATH DEMONSTRATION COMPLETED")
    print("=" * 50)


# ==========================================
# PROGRAM EXECUTION
# ==========================================

if __name__ == "__main__":
    main()
