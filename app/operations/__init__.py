"""
app/operations/__init__.py

Contains four basic arithmetic functions: addition, subtraction,
multiplication, and division. Each function accepts two float
arguments and returns a float result.
"""


def addition(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtraction(a: float, b: float) -> float:
    """Return the result of subtracting b from a."""
    return a - b


def multiplication(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def division(a: float, b: float) -> float:
    """Return the result of dividing a by b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b
