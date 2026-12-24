# OwnMath Project Documentation

OwnMath is a beginner-friendly, pure-Python mathematics library. It provides common arithmetic, algebra, number-theory, logarithm, rounding, trigonometry, and quadratic-equation operations without third-party runtime dependencies.

## Requirements

- Python 3.9 or later
- No third-party runtime dependencies

## Installation

Clone or download the project, enter its directory, and install it in editable mode:

```bash
python -m pip install -e .
```

## Basic Usage

```python
import ownmath

print(ownmath.add(10, 20))
print(ownmath.sqrt(25))
print(ownmath.factorial(5))
print(ownmath.is_prime(17))
print(ownmath.gcd(12, 18))
```

Output:

```text
30
5.0
120
True
6
```

## Running the Project Demo

```bash
python main.py
```

`main.py` calls the public OwnMath functions and displays PASS/FAIL results for example operations.

## Running Tests

```bash
python -m pytest -q
```

Or use unittest:

```bash
python -m unittest discover -s tests -v
```

## Arithmetic API

### `add(x, y)`

Returns the sum of `x` and `y`.

```python
ownmath.add(10, 5)  # 15
```

### `subtract(x, y)`

Returns `x - y`.

```python
ownmath.subtract(10, 5)  # 5
```

### `mul(x, y)`

Returns the product of `x` and `y`.

```python
ownmath.mul(4, 3)  # 12
```

### `div(x, y)`

Returns `x / y`. Raises `ZeroDivisionError` when `y` is zero.

```python
ownmath.div(20, 4)  # 5.0
```

### `pow(x, y)`

Raises `x` to the power `y`.

```python
ownmath.pow(2, 3)  # 8
```

### `mod(x, y)`

Returns the remainder of `x` divided by `y`. Raises `ZeroDivisionError` when `y` is zero.

```python
ownmath.mod(10, 3)  # 1
```

### `floor_div(x, y)`

Returns the integer floor quotient. Raises `ZeroDivisionError` when `y` is zero.

```python
ownmath.floor_div(10, 3)  # 3
```

## Algebra API

### `square(x)`

Returns `x` multiplied by itself.

```python
ownmath.square(5)  # 25
```

### `cube(x)`

Returns `x` multiplied by itself three times.

```python
ownmath.cube(3)  # 27
```

### `sqrt(x, tolerance=1e-12)`

Uses Newton's method to calculate the non-negative square root. Raises `ValueError` for negative values or a non-positive tolerance.

```python
ownmath.sqrt(25)    # 5.0
ownmath.sqrt(0.25)  # approximately 0.5
```

### `linear_solve(a, b)`

Solves the equation `ax + b = 0`.

- Returns the unique solution when `a != 0`.
- Returns `None` when every value of `x` is a solution.
- Raises `ValueError` when no solution exists.

```python
ownmath.linear_solve(2, -8)  # 4.0
ownmath.linear_solve(0, 0)   # None
```

## Number-Theory API

### `factorial(n)`

Calculates `n!`. Raises `ValueError` for negative or non-integer values.

```python
ownmath.factorial(5)  # 120
```

### `is_prime(n)`

Returns `True` when `n` is prime and `False` otherwise.

```python
ownmath.is_prime(17)  # True
ownmath.is_prime(18)  # False
```

### `gcd(a, b)`

Returns the greatest common divisor. Negative arguments are supported.

```python
ownmath.gcd(12, 18)   # 6
ownmath.gcd(-12, 18)  # 6
```

### `lcm(a, b)`

Returns the least common multiple.

```python
ownmath.lcm(12, 18)  # 36
ownmath.lcm(0, 5)    # 0
```

## Rounding API

### `absolute(x)`

Returns the absolute value of `x`.

```python
ownmath.absolute(-25)  # 25
```

### `floor(x)`

Rounds `x` down to the nearest integer.

```python
ownmath.floor(-3.7)  # -4
```

### `ceiling(x)`

Rounds `x` up to the nearest integer.

```python
ownmath.ceiling(-3.7)  # -3
```

### `round_number(x)`

Rounds to the nearest integer. Values exactly halfway between integers are rounded away from zero.

```python
ownmath.round_number(2.5)   # 3
ownmath.round_number(-2.5)  # -3
```

## Logarithm API

### `logarithm(x, base, iterations=60)`

Calculates an approximation of the logarithm of `x` with the specified base.

Requirements:

- `x` must be positive.
- `base` must be positive and cannot equal 1.
- Invalid values raise `ValueError`.

```python
ownmath.logarithm(8, 2)    # approximately 3.0
ownmath.logarithm(10, 10)  # approximately 1.0
ownmath.logarithm(0.25, 2) # approximately -2.0
```

## Trigonometry API

All trigonometric functions use radians.

Available constants:

- `ownmath.PI`
- `ownmath.HALF_PI`
- `ownmath.TAU`

### `sin(x)`

Calculates sine using a Taylor series.

```python
ownmath.sin(ownmath.PI / 2)  # approximately 1.0
```

### `cos(x)`

Calculates cosine using a Taylor series.

```python
ownmath.cos(ownmath.PI)  # approximately -1.0
```

### `tan(x)`

Calculates tangent. Raises `ValueError` for undefined angles.

```python
ownmath.tan(ownmath.PI / 4)  # approximately 1.0
```

### `asin(x)`

Calculates inverse sine. `x` must be between `-1` and `1`.

```python
ownmath.asin(1)  # approximately π/2
```

### `acos(x)`

Calculates inverse cosine. `x` must be between `-1` and `1`.

```python
ownmath.acos(1)  # 0.0
```

### `atan(x)`

Calculates inverse tangent.

```python
ownmath.atan(1)  # approximately π/4
```

Trigonometric functions reject booleans, non-numeric values, and infinite values.

## Quadratic-Equation API

For the quadratic equation:

```text
ax² + bx + c = 0
```

### `discriminant(a, b, c)`

Returns:

```text
b² - 4ac
```

Raises `ValueError` when `a` is zero.

```python
ownmath.discriminant(1, -5, 6)  # 1
```

### `solve_quadratic(a, b, c)`

Solves a quadratic equation and returns real roots as a tuple.

- One repeated root returns a one-item tuple.
- Two roots return a two-item tuple.
- Negative discriminants raise `ValueError`.

```python
ownmath.solve_quadratic(1, -5, 6)  # (3.0, 2.0)
ownmath.solve_quadratic(1, 2, 1)   # (-1.0,)
```

## Error Handling

| Error | Common Cause |
|---|---|
| `ZeroDivisionError` | Division, modulo, or floor division by zero |
| `ValueError` | Negative square root, invalid logarithm arguments, invalid factorial, invalid quadratic discriminant, or invalid inverse-trigonometric input |
| `TypeError` | Unsupported or incompatible argument types where applicable |

## Project Structure

```text
OwnMath-Library-/
├── main.py
├── README.md
├── DOCUMENTATION.md
├── pyproject.toml
├── ownmath/
│   ├── __init__.py
│   ├── algebra.py
│   ├── arithmetic.py
│   ├── logarithms.py
│   ├── number_theory.py
│   ├── quadratic.py
│   ├── rounding.py
│   └── trigonometry.py
└── tests/
```

## Public API Import

Functions can be imported directly from the package:

```python
from ownmath import add, sqrt, factorial, gcd

print(add(2, 3))
print(sqrt(16))
print(factorial(5))
print(gcd(12, 18))
```

## Development Notes

- Keep public exports synchronized in `ownmath/__init__.py`.
- Add unit tests for every public function and error condition.
- Run the complete test suite before publishing a version.
- Avoid third-party runtime dependencies to preserve the library's pure-Python design.
