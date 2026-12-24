"""Simple test runner for the OwnMath public API."""

from __future__ import annotations

from collections.abc import Callable

import ownmath


TestFunction = Callable[[], object]


def test_add() -> object:
    return ownmath.add(10, 20)


def test_subtract() -> object:
    return ownmath.subtract(20, 10)


def test_multiply() -> object:
    return ownmath.mul(5, 4)


def test_divide() -> object:
    return ownmath.div(20, 4)


def test_square() -> object:
    return ownmath.square(5)


def test_cube() -> object:
    return ownmath.cube(3)


def test_square_root() -> object:
    return ownmath.sqrt(25)


def test_factorial() -> object:
    return ownmath.factorial(5)


def test_is_prime() -> object:
    return ownmath.is_prime(17)


def test_gcd() -> object:
    return ownmath.gcd(12, 18)


def test_lcm() -> object:
    return ownmath.lcm(12, 18)


def test_absolute() -> object:
    return ownmath.absolute(-25)


def test_logarithm() -> object:
    return ownmath.logarithm(10, 2)


def test_floor() -> object:
    return ownmath.floor(-3.7)


def test_ceiling() -> object:
    return ownmath.ceiling(-3.7)


def test_round_number() -> object:
    return ownmath.round_number(3.7)


def test_sine() -> object:
    return ownmath.sin(ownmath.PI / 2)


def test_cosine() -> object:
    return ownmath.cos(ownmath.PI / 2)


def test_tangent() -> object:
    return ownmath.tan(ownmath.PI / 4)


def test_inverse_sine() -> object:
    return ownmath.asin(1)


def test_inverse_cosine() -> object:
    return ownmath.acos(1)


def test_inverse_tangent() -> object:
    return ownmath.atan(1)


def test_linear_solve() -> object:
    return ownmath.linear_solve(2, -8)


def test_quadratic_discriminant() -> object:
    return ownmath.discriminant(1, -5, 6)


def test_quadratic_roots() -> object:
    return ownmath.solve_quadratic(1, -5, 6)


TESTS: tuple[tuple[str, TestFunction], ...] = (
    ("Addition", test_add),
    ("Subtraction", test_subtract),
    ("Multiplication", test_multiply),
    ("Division", test_divide),
    ("Square", test_square),
    ("Cube", test_cube),
    ("Square root", test_square_root),
    ("Factorial", test_factorial),
    ("Prime check", test_is_prime),
    ("GCD", test_gcd),
    ("LCM", test_lcm),
    ("Absolute value", test_absolute),
    ("Logarithm", test_logarithm),
    ("Floor", test_floor),
    ("Ceiling", test_ceiling),
    ("Round", test_round_number),
    ("Sine", test_sine),
    ("Cosine", test_cosine),
    ("Tangent", test_tangent),
    ("Inverse sine", test_inverse_sine),
    ("Inverse cosine", test_inverse_cosine),
    ("Inverse tangent", test_inverse_tangent),
    ("Linear equation", test_linear_solve),
    ("Quadratic discriminant", test_quadratic_discriminant),
    ("Quadratic roots", test_quadratic_roots),
)


def format_result(value: object) -> str:
    """Format floats cleanly while preserving text and tuples."""
    if isinstance(value, float):
        if abs(value) >= 1_000_000 or (0 < abs(value) < 1e-6):
            return f"{value:.6e}"
        return f"{value:.6f}".rstrip("0").rstrip(".")
    if isinstance(value, tuple):
        return "(" + ", ".join(format_result(item) for item in value) + ")"
    return str(value)


def main() -> int:
    """Run all OwnMath function tests and print their results."""
    print("OWNMATH TEST")

    failed = 0
    for name, test in TESTS:
        try:
            result = test()
        except Exception as error:
            failed += 1
            print(f"FAIL {name:<24} {type(error).__name__}: {error}")
        else:
            print(f"PASS {name:<24} {format_result(result)}")

    print(f"\n{len(TESTS) - failed}/{len(TESTS)} tests passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())