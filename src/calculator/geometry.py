"""Simple geometry helpers."""

from __future__ import annotations

import math

Number = float | int


def _require_length(value: Number, name: str) -> float:
    """Return ``value`` as a finite, non-negative length."""
    if math.isnan(value) or math.isinf(value):
        raise ValueError(f"{name} must be a finite number")
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    return float(value)


def circle_area(radius: Number) -> float:
    """Return the area of a circle with the given ``radius``.

    Raises:
        ValueError: If ``radius`` is negative or not finite.
    """
    r = _require_length(radius, "radius")
    return math.pi * r ** 2


def rectangle_area(width: Number, height: Number) -> float:
    """Return the area of a rectangle.

    Raises:
        ValueError: If ``width`` or ``height`` is negative or not finite.
    """
    return _require_length(width, "width") * _require_length(height, "height")


def triangle_area(base: Number, height: Number) -> float:
    """Return the area of a triangle.

    Raises:
        ValueError: If ``base`` or ``height`` is negative or not finite.
    """
    return 0.5 * _require_length(base, "base") * _require_length(height, "height")


def hypotenuse(a: Number, b: Number) -> float:
    """Return the hypotenuse length of a right triangle with legs ``a`` and ``b``.

    Raises:
        ValueError: If ``a`` or ``b`` is negative or not finite.
    """
    return math.hypot(_require_length(a, "a"), _require_length(b, "b"))
