"""Integer sequence and number-theory helpers.

These are hand-rolled rather than delegating to ``math.factorial`` / ``math.gcd``
because the package exists to practice writing and testing algorithms.
"""

from __future__ import annotations


def _require_int(value: object, name: str) -> int:
    """Return ``value`` as an ``int``, rejecting bools and non-integers."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")
    return value


def factorial(n: int) -> int:
    """Return ``n!``.

    Raises:
        TypeError: If ``n`` is not an ``int``.
        ValueError: If ``n`` is negative.
    """
    _require_int(n, "n")
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> int:
    """Return the ``n``-th Fibonacci number (0-indexed, ``fib(0) == 0``).

    Raises:
        TypeError: If ``n`` is not an ``int``.
        ValueError: If ``n`` is negative.
    """
    _require_int(n, "n")
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def is_prime(n: int) -> bool:
    """Return ``True`` if ``n`` is a prime number.

    Raises:
        TypeError: If ``n`` is not an ``int``.
    """
    _require_int(n, "n")
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of ``a`` and ``b``.

    Raises:
        TypeError: If ``a`` or ``b`` is not an ``int``.
    """
    _require_int(a, "a")
    _require_int(b, "b")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
