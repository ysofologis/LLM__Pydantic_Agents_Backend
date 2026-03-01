"""
Math Tools for Pydantic AI Agents.
"""

import math
from typing import Union


def add(a: float, b: float) -> float:
    """
    Add two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """
    Subtract b from a.

    Args:
        a: First number
        b: Second number

    Returns:
        Difference of a and b
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers.

    Args:
        a: First number
        b: Second number

    Returns:
        Product of a and b
    """
    return a * b


def divide(a: float, b: float) -> float:
    """
    Divide a by b.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Quotient of a and b

    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: float, exponent: float) -> float:
    """
    Calculate base raised to the power of exponent.

    Args:
        base: The base number
        exponent: The exponent

    Returns:
        base raised to the power of exponent
    """
    return base**exponent


def square_root(x: float) -> float:
    """
    Calculate the square root of x.

    Args:
        x: The number to find the square root of

    Returns:
        Square root of x

    Raises:
        ValueError: If x is negative
    """
    if x < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return math.sqrt(x)


def modulo(a: float, b: float) -> float:
    """
    Calculate a modulo b (remainder of a divided by b).

    Args:
        a: Dividend
        b: Divisor

    Returns:
        Remainder of a divided by b
    """
    return a % b


def abs_value(x: float) -> float:
    """
    Calculate the absolute value of x.

    Args:
        x: The number

    Returns:
        Absolute value of x
    """
    return abs(x)


def factorial(n: int) -> int:
    """
    Calculate the factorial of n.

    Args:
        n: Non-negative integer

    Returns:
        n! (factorial of n)

    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(n)


def percentage(part: float, whole: float) -> float:
    """
    Calculate what percentage part is of whole.

    Args:
        part: The part value
        whole: The whole value

    Returns:
        Percentage (0-100)
    """
    if whole == 0:
        raise ValueError("Cannot calculate percentage with zero whole")
    return (part / whole) * 100
