"""Simple geometry helpers."""

from __future__ import annotations

import math

Number = float | int


def circle_area(radius: Number) -> float:
    """Return the area of a circle with the given ``radius``.

    Raises:
        ValueError: If ``radius`` is negative.
    """
    if radius < 0:
        raise ValueError("radius must be non-negative")
    return math.pi * radius ** 2


def rectangle_area(width: Number, height: Number) -> Number:
    """Return the area of a rectangle.

    Raises:
        ValueError: If ``width`` or ``height`` is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("width and height must be non-negative")
    return width * height


def triangle_area(base: Number, height: Number) -> float:
    """Return the area of a triangle.

    Raises:
        ValueError: If ``base`` or ``height`` is negative.
    """
    if base < 0 or height < 0:
        raise ValueError("base and height must be non-negative")
    return 0.5 * base * height


def hypotenuse(a: Number, b: Number) -> float:
    """Return the hypotenuse length of a right triangle with legs ``a`` and ``b``."""
    return math.hypot(a, b)
