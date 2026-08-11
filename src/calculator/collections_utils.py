"""Helpers for working with iterables."""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import TypeVar

T = TypeVar("T")
H = TypeVar("H", bound=Hashable)


def unique(items: Iterable[H]) -> list[H]:
    """Return the items with duplicates removed, preserving first-seen order."""
    seen: set[H] = set()
    result: list[H] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def chunk(items: list[T], size: int) -> list[list[T]]:
    """Split ``items`` into consecutive chunks of at most ``size`` elements.

    Raises:
        ValueError: If ``size`` is not positive.
    """
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(0, len(items), size)]


def flatten(nested: Iterable[Iterable[T]]) -> list[T]:
    """Flatten one level of nesting."""
    return [item for sublist in nested for item in sublist]


def frequencies(items: Iterable[H]) -> dict[H, int]:
    """Return a mapping of each item to how many times it appears."""
    counts: dict[H, int] = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts
