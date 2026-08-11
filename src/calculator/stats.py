"""Simple descriptive statistics helpers."""

from __future__ import annotations

from collections.abc import Iterable

from calculator._validation import Number, require_numbers


def mean(values: Iterable[Number]) -> float:
    """Return the arithmetic mean of ``values``.

    Raises:
        TypeError: If ``values`` is not an iterable of numbers.
        ValueError: If ``values`` is empty.
    """
    numbers = require_numbers(values)
    return sum(numbers) / len(numbers)


def median(values: Iterable[Number]) -> float:
    """Return the median of ``values``.

    Raises:
        TypeError: If ``values`` is not an iterable of numbers.
        ValueError: If ``values`` is empty.
    """
    ordered = sorted(require_numbers(values))
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2


def variance(values: Iterable[Number]) -> float:
    """Return the population variance of ``values``.

    Raises:
        TypeError: If ``values`` is not an iterable of numbers.
        ValueError: If ``values`` is empty.
    """
    numbers = require_numbers(values)
    mu = mean(numbers)
    return sum((x - mu) ** 2 for x in numbers) / len(numbers)


def std_dev(values: Iterable[Number]) -> float:
    """Return the population standard deviation of ``values``.

    Raises:
        TypeError: If ``values`` is not an iterable of numbers.
        ValueError: If ``values`` is empty.
    """
    return variance(values) ** 0.5
