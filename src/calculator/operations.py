"""Basic arithmetic operations."""

from __future__ import annotations

import math

from calculator._validation import Number, require_number


def add(a: Number, b: Number) -> Number:
    """Return the sum of ``a`` and ``b``.

    Raises:
        TypeError: If either argument is not a number.
    """
    require_number(a, "a")
    require_number(b, "b")
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference of ``a`` and ``b``.

    Raises:
        TypeError: If either argument is not a number.
    """
    require_number(a, "a")
    require_number(b, "b")
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of ``a`` and ``b``.

    Raises:
        TypeError: If either argument is not a number.
    """
    require_number(a, "a")
    require_number(b, "b")
    return a * b


def divide(a: Number, b: Number) -> float:
    """Return ``a`` divided by ``b``.

    Raises:
        TypeError: If either argument is not a number.
        ZeroDivisionError: If ``b`` is zero.
    """
    require_number(a, "a")
    require_number(b, "b")
    if b == 0:
        raise ZeroDivisionError("division by zero is undefined")
    return a / b


def power(base: Number, exponent: Number) -> Number:
    """Return ``base`` raised to ``exponent``.

    Raises:
        TypeError: If either argument is not a number.
        ZeroDivisionError: If ``base`` is zero and ``exponent`` is negative.
        ValueError: If ``base`` is negative and ``exponent`` is a finite
            non-integer, which has no real-valued result.
    """
    require_number(base, "base")
    require_number(exponent, "exponent")
    if base == 0 and exponent < 0:
        raise ZeroDivisionError("zero cannot be raised to a negative power")
    if (
        base < 0
        and isinstance(exponent, float)
        and math.isfinite(exponent)
        and not exponent.is_integer()
    ):
        raise ValueError(
            "a negative base with a fractional exponent has no real result"
        )
    return base ** exponent
