"""A small sample calculator package used to demonstrate unit testing and coverage."""

from calculator.operations import add, subtract, multiply, divide, power
from calculator.stats import mean, median, variance, std_dev
from calculator.string_utils import reverse, is_palindrome, word_count, capitalize_words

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
]
