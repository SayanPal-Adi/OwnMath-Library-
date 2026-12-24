"""Command-line demonstration for the OwnMath public API."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

import ownmath


BANNER = "OwnMath Library"


def format_value(value: object) -> str:
    """Format demonstration values in a readable and consistent form."""
    if isinstance(value, float):
        if value == 0:
            return "0"
        if abs(value) >= 1_000_000 or abs(value) < 1e-6:
            return f"{value:.6e}"
        return f"{value:.6f}".rstrip("0").rstrip(".")
    if isinstance(value, tuple):
        return "(" + ", ".join(format_value(item) for item in value) + ")"
    return str(value)


def print_section(title: str) -> None:
    """Print a section heading."""
    print(f"\n{title}")
    print("-" * len(title))


def print_result(label: str, value: object) -> None:
    """Print one labeled result."""
    print(f"  {label:<24} {format_value(value)}")


def demonstrate_arithmetic() -> None:
    print_section("Arithmetic")
    print_result("Addition", ownmath.add(10, 20))
    print_result("Subtraction", ownmath.subtract(20, 10))
    print_result("Multiplication", ownmath.mul(5, 4))
    print_result("Division", ownmath.div(20, 4))
    print_result("Power", ownmath.pow(2, 10))
    print_result("Modulo", ownmath.mod(10, 3))
    print_result("Floor division", ownmath.floor_div(10, 3))


def demonstrate_algebra() -> None:
    print_section("Algebra")
    print_result("Square", ownmath.square(5))
    print_result("Cube", ownmath.cube(3))
    print_result("Square root", ownmath.sqrt(25))
    print_result("Linear solve (2x-8)", ownmath.linear_solve(2, -8))


def demonstrate_number_theory() -> None:
    print_section("Number Theory")
    print_result("Factorial (5!)", ownmath.factorial(5))
    print_result("Is 17 prime?", ownmath.is_prime(17))
    print_result("GCD (12, 18)", ownmath.gcd(12, 18))
    print_result("LCM (12, 18)", ownmath.lcm(12, 18))


def demonstrate_rounding_and_logs() -> None:
    print_section("Rounding and Logarithms")
    print_result("Absolute", ownmath.absolute(-25))
    print_result("Floor", ownmath.floor(-3.7))
    print_result("Ceiling", ownmath.ceiling(-3.7))
    print_result("Round", ownmath.round_number(3.7))
    print_result("Log base 2 (8)", ownmath.logarithm(8, 2))


def demonstrate_trigonometry() -> None:
    print_section("Trigonometry (radians)")
    print_result("Sine (π/2)", ownmath.sin(ownmath.PI / 2))
    print_result("Cosine (π)", ownmath.cos(ownmath.PI))
    print_result("Tangent (π/4)", ownmath.tan(ownmath.PI / 4))
    print_result("Arcsine (1)", ownmath.asin(1))
    print_result("Arccosine (1)", ownmath.acos(1))
    print_result("Arctangent (1)", ownmath.atan(1))


def demonstrate_quadratics() -> None:
    print_section("Quadratic Equations")
    print_result("Discriminant", ownmath.discriminant(1, -5, 6))
    print_result("Roots of x²-5x+6", ownmath.solve_quadratic(1, -5, 6))


def run_demo() -> None:
    """Run every section of the public OwnMath demonstration."""
    print(f"\n{BANNER} v{ownmath.__version__}")
    demonstrate_arithmetic()
    demonstrate_algebra()
    demonstrate_number_theory()
    demonstrate_rounding_and_logs()
    demonstrate_trigonometry()
    demonstrate_quadratics()
    print()


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Display examples from the OwnMath public API.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {ownmath.__version__}",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse command-line arguments and run the demonstration."""
    parser = build_parser()
    parser.parse_args(argv)
    run_demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())