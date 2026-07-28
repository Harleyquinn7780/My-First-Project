"""A small sample calculator package used to demonstrate unit testing and coverage."""

from calculator.collections_utils import chunk, flatten, frequencies, unique
from calculator.geometry import (
    circle_area,
    hypotenuse,
    rectangle_area,
    triangle_area,
)
from calculator.operations import add, divide, multiply, power, subtract
from calculator.temperature import (
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    kelvin_to_celsius,
)
from calculator.sequences import factorial, fibonacci, gcd, is_prime
from calculator.stats import mean, median, std_dev, variance
from calculator.string_utils import (
    capitalize_words,
    is_palindrome,
    reverse,
    word_count,
)

__all__ = [
    "add",
    "subtract",
    "multiply",
    "divide",
    "power",
    "mean",
    "median",
    "variance",
    "std_dev",
    "reverse",
    "is_palindrome",
    "word_count",
    "capitalize_words",
    "circle_area",
    "rectangle_area",
    "triangle_area",
    "hypotenuse",
    "factorial",
    "fibonacci",
    "is_prime",
    "gcd",
    "celsius_to_fahrenheit",
    "fahrenheit_to_celsius",
    "celsius_to_kelvin",
    "kelvin_to_celsius",
    "unique",
    "chunk",
    "flatten",
    "frequencies",
]
