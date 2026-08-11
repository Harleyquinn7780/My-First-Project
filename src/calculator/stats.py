"""Simple descriptive statistics helpers."""

from __future__ import annotations

from collections.abc import Sequence

from calculator._types import Number


def _require_non_empty(values: Sequence[Number]) -> None:
    if len(values) == 0:
        raise ValueError("values must not be empty")


def mean(values: Sequence[Number]) -> float:
    """Return the arithmetic mean of ``values``."""
    _require_non_empty(values)
    return sum(values) / len(values)


def median(values: Sequence[Number]) -> float:
    """Return the median of ``values``."""
    _require_non_empty(values)
    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2


def variance(values: Sequence[Number]) -> float:
    """Return the population variance of ``values``."""
    _require_non_empty(values)
    mu = mean(values)
    return sum((x - mu) ** 2 for x in values) / len(values)


def std_dev(values: Sequence[Number]) -> float:
    """Return the population standard deviation of ``values``."""
    return variance(values) ** 0.5
