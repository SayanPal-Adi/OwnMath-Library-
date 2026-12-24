
"""
OwnMath - Centralised Exception Handler
"""


def handle_exception(func, *args, **kwargs):
    """
    Execute a function and handle common exceptions.
    """

    try:
        return func(*args, **kwargs)

    except ZeroDivisionError as error:
        return f"Division Error: {error}"

    except TypeError as error:
        return f"Type Error: {error}"

    except ValueError as error:
        return f"Value Error: {error}"

    except OverflowError as error:
        return f"Overflow Error: {error}"

    except Exception as error:
        return f"Unexpected Error: {error}"
