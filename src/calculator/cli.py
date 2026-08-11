"""Command line interface for the sample calculator package."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from calculator import operations, stats, string_utils

BINARY_OPERATIONS = {
    "add": operations.add,
    "subtract": operations.subtract,
    "multiply": operations.multiply,
    "divide": operations.divide,
    "power": operations.power,
}

STATS_OPERATIONS = {
    "mean": stats.mean,
    "median": stats.median,
    "variance": stats.variance,
    "std-dev": stats.std_dev,
}

TEXT_OPERATIONS = {
    "reverse": string_utils.reverse,
    "is-palindrome": string_utils.is_palindrome,
    "word-count": string_utils.word_count,
    "capitalize-words": string_utils.capitalize_words,
}


def build_parser() -> argparse.ArgumentParser:
    """Return the argument parser for the ``calculator`` command."""
    parser = argparse.ArgumentParser(
        prog="calculator",
        description="Run arithmetic, statistics and string helpers.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    calc = subparsers.add_parser("calc", help="apply a binary arithmetic operation")
    calc.add_argument("operation", choices=sorted(BINARY_OPERATIONS))
    calc.add_argument("a", type=float)
    calc.add_argument("b", type=float)

    describe = subparsers.add_parser("stats", help="summarise a list of numbers")
    describe.add_argument("operation", choices=sorted(STATS_OPERATIONS))
    describe.add_argument("values", type=float, nargs="+")

    text = subparsers.add_parser("text", help="apply a string helper")
    text.add_argument("operation", choices=sorted(TEXT_OPERATIONS))
    text.add_argument("text")

    return parser


def run(argv: Sequence[str] | None = None) -> str:
    """Return the formatted result of the command described by ``argv``."""
    args = build_parser().parse_args(argv)
    if args.command == "calc":
        return str(BINARY_OPERATIONS[args.operation](args.a, args.b))
    if args.command == "stats":
        return str(STATS_OPERATIONS[args.operation](args.values))
    return str(TEXT_OPERATIONS[args.operation](args.text))


def main(argv: Sequence[str] | None = None) -> int:
    """Print the result of the requested operation and return an exit code."""
    try:
        print(run(argv))
    except (ValueError, ZeroDivisionError) as exc:
        print(f"error: {exc}")
        return 1
    return 0
