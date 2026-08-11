"""Basic arithmetic operations."""

from __future__ import annotations

from calculator._types import Number


def add(a: Number, b: Number) -> Number:
    """Return the sum of ``a`` and ``b``."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference of ``a`` and ``b``."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of ``a`` and ``b``."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Return ``a`` divided by ``b``.

    Raises:
        ZeroDivisionError: If ``b`` is zero.
    """
    if b == 0:
        raise ZeroDivisionError("division by zero is undefined")
    return a / b


def power(base: Number, exponent: Number) -> Number:
    """Return ``base`` raised to ``exponent``."""
    return base ** exponent
