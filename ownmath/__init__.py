
"""
OwnMath: A pure-Python mathematics library.

Provides arithmetic, algebra, number theory,
rounding, logarithmic, trigonometric and
quadratic equation operations.
"""

# ==========================================
# ARITHMETIC OPERATIONS
# ==========================================

from .arithmetic import (
    add,
    subtract,
    mul,
    div,
    pow,
    mod,
    floor_div
)


# ==========================================
# ALGEBRA OPERATIONS
# ==========================================

from .algebra import (
    square,
    cube,
    sqrt,
    linear_solve
)


# ==========================================
# NUMBER THEORY
# ==========================================

from .number_theory import (
    factorial,
    is_prime,
    gcd,
    lcm
)


# ==========================================
# ROUNDING OPERATIONS
# ==========================================

from .rounding import (
    absolute,
    floor,
    ceiling,
    round_number
)


# ==========================================
# LOGARITHMIC OPERATIONS
# ==========================================

from .logarithms import logarithm


# ==========================================
# TRIGONOMETRIC OPERATIONS
# ==========================================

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


# ==========================================
# QUADRATIC EQUATIONS
# ==========================================

from .quadratic import (
    discriminant,
    solve_quadratic
)


# ==========================================
# EXCEPTION HANDLING
# ==========================================

from .exceptions import handle_exception


# ==========================================
# PACKAGE VERSION
# ==========================================

__version__ = "1.0.0"


# ==========================================
# PUBLIC API
# ==========================================

__all__ = [
    # Arithmetic
    "add",
    "subtract",
    "mul",
    "div",
    "pow",
    "mod",
    "floor_div",

    # Algebra
    "square",
    "cube",
    "sqrt",
    "linear_solve",

    # Number Theory
    "factorial",
    "is_prime",
    "gcd",
    "lcm",

    # Rounding
    "absolute",
    "floor",
    "ceiling",
    "round_number",

    # Logarithms
    "logarithm",

    # Trigonometry
    "PI",
    "HALF_PI",
    "TAU",
    "sin",
    "cos",
    "tan",
    "asin",
    "acos",
    "atan",

    # Quadratic Equations
    "discriminant",
    "solve_quadratic",

    # Exception Handling
    "handle_exception",

    # Version
    "__version__"
]
