"""Shared input validation helpers.

Validating at the public API boundary means callers get an explicit, descriptive
error instead of a cryptic failure from deep inside an operation (or, worse, a
plausible-looking result computed from the wrong kind of value).
"""

from __future__ import annotations

from collections.abc import Iterable

Number = float | int


def require_number(value: object, name: str) -> Number:
    """Return ``value`` if it is a real number, otherwise raise ``TypeError``.

    ``bool`` is rejected: arithmetic on ``True``/``False`` is almost always a
    mistake, and silently treating them as ``1``/``0`` hides it.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be an int or float, got {type(value).__name__}")
    return value


def require_text(value: object, name: str = "text") -> str:
    """Return ``value`` if it is a ``str``, otherwise raise ``TypeError``."""
    if not isinstance(value, str):
        raise TypeError(f"{name} must be a str, got {type(value).__name__}")
    return value


def require_numbers(values: object, name: str = "values") -> tuple[Number, ...]:
    """Return ``values`` as a tuple of numbers.

    Raises:
        TypeError: If ``values`` is not an iterable of numbers, or is text or
            bytes-like (iterating those yields characters or byte values, which
            would quietly produce a plausible-looking result).
        ValueError: If ``values`` is empty.
    """
    if isinstance(values, (str, bytes, bytearray, memoryview)) or not isinstance(
        values, Iterable
    ):
        raise TypeError(
            f"{name} must be an iterable of numbers, got {type(values).__name__}"
        )
    numbers = tuple(values)
    if not numbers:
        raise ValueError(f"{name} must not be empty")
    for index, value in enumerate(numbers):
        require_number(value, f"{name}[{index}]")
    return numbers
