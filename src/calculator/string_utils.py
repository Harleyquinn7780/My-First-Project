"""Small string utility helpers."""

from __future__ import annotations


def reverse(text: str) -> str:
    """Return ``text`` reversed."""
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """Return ``True`` if ``text`` reads the same forwards and backwards.

    Comparison ignores case and non-alphanumeric characters.
    """
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())


def capitalize_words(text: str) -> str:
    """Return ``text`` with the first letter of each word capitalized."""
    return " ".join(word.capitalize() for word in text.split())
