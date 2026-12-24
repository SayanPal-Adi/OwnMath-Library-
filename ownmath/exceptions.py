
"""
OwnMath - Custom Exception Handling
"""


class OwnMathError(Exception):
    """Base exception for OwnMath."""
    pass


class DivisionByZeroError(OwnMathError):
    """Raised when division by zero is attempted."""
    pass


class NegativeSquareRootError(OwnMathError):
    """Raised when square root of a negative number is attempted."""
    pass


class InvalidInputError(OwnMathError):
    """Raised when an invalid input is provided."""
    pass


class MathematicalDomainError(OwnMathError):
    """Raised when an operation is outside its mathematical domain."""
    pass


class MathematicalOverflowError(OwnMathError):
    """Raised when a mathematical result exceeds supported limits."""
    pass
