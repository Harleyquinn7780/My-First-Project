"""Small string utility helpers."""

from __future__ import annotations

from calculator._validation import require_text


def reverse(text: str) -> str:
    """Return ``text`` reversed.

    Raises:
        TypeError: If ``text`` is not a ``str``.
    """
    require_text(text)
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """Return ``True`` if ``text`` reads the same forwards and backwards.

    Comparison ignores case and non-alphanumeric characters.

    Raises:
        TypeError: If ``text`` is not a ``str``.
    """
    require_text(text)
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``.

    Raises:
        TypeError: If ``text`` is not a ``str``.
    """
    require_text(text)
    return len(text.split())


def capitalize_words(text: str) -> str:
    """Return ``text`` with the first letter of each word capitalized.

    Raises:
        TypeError: If ``text`` is not a ``str``.
    """
    require_text(text)
    return " ".join(word.capitalize() for word in text.split())
