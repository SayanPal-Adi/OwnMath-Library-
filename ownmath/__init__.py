"""OwnMath: a pure-Python mathematics library."""

# Re-export the implementation modules as a small public package API.

from .arithmetic import add, subtract, mul, div, pow, mod, floor_div
from .algebra import square, cube, sqrt, linear_solve
from .number_theory import factorial, is_prime, gcd, lcm
from .rounding import absolute, floor, ceiling, round_number
from .logarithms import logarithm
from .trigonometry import (
    PI,
    HALF_PI,
    TAU,
    sin,
    cos,
    tan,
    asin,
    acos,
    atan
)
from .quadratic import discriminant, solve_quadratic

__version__ = "1.0.0"

__all__ = [
    "add", "subtract", "mul", "div", "pow", "mod", "floor_div",
    "square", "cube", "sqrt", "linear_solve",
    "factorial", "is_prime", "gcd", "lcm",
    "absolute", "floor", "ceiling", "round_number",
    "logarithm",
    "discriminant", "solve_quadratic"
]
