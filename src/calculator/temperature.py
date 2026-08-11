"""Temperature unit conversion helpers."""

from __future__ import annotations

Number = float | int

_ABSOLUTE_ZERO_C = -273.15


def celsius_to_fahrenheit(celsius: Number) -> float:
    """Convert a temperature in Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: Number) -> float:
    """Convert a temperature in Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius: Number) -> float:
    """Convert a temperature in Celsius to Kelvin.

    Raises:
        ValueError: If ``celsius`` is below absolute zero.
    """
    if celsius < _ABSOLUTE_ZERO_C:
        raise ValueError("temperature below absolute zero")
    return celsius - _ABSOLUTE_ZERO_C


def kelvin_to_celsius(kelvin: Number) -> float:
    """Convert a temperature in Kelvin to Celsius.

    Raises:
        ValueError: If ``kelvin`` is negative.
    """
    if kelvin < 0:
        raise ValueError("kelvin must be non-negative")
    return kelvin + _ABSOLUTE_ZERO_C
