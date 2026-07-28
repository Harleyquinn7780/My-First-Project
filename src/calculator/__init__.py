"""A small sample calculator package used to demonstrate unit testing and coverage."""

from calculator.operations import add, subtract, multiply, divide, power
from calculator.stats import mean, median, variance, std_dev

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
]
