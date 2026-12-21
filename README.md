# OwnMath

OwnMath is a beginner-friendly Python mathematics library. Its mathematical
functions are implemented using Python syntax, operators, loops and
conditionals rather than third-party mathematics libraries.

## Features

- Arithmetic: add, subtract, multiply, divide, power, modulo and floor division
- Algebra: square, cube, square root, linear equations and quadratic equations
- Number theory: factorial, prime checking, GCD and LCM
- Rounding: absolute value, floor, ceiling and rounding
- Logarithms: approximate logarithms using binary search

## Requirements

- Python 3.9 or later
- No third-party runtime dependencies

## Install locally

From the project root:

```bash
python -m pip install -e .
```

## Usage

```python
import ownmath

print(ownmath.add(10, 20))
print(ownmath.sqrt(25))
print(ownmath.factorial(5))
print(ownmath.is_prime(17))
print(ownmath.logarithm(10, 2))
```

## Run the demonstration

```bash
python main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Notes

- `sqrt` and `logarithm` return numerical approximations.
- `round_number` rounds halfway values away from zero.
- `factorial`, `gcd`, and `lcm` validate integer inputs.
- Division by zero raises `ZeroDivisionError`.

## License

MIT
# OwnMath-Library-
