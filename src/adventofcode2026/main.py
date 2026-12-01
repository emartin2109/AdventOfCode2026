import argparse
import importlib
from pathlib import Path

MIN_DAY = 1
MAX_DAY = 25


def day_number(value: str) -> int:
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{value!r} is not an integer")
    if not MIN_DAY <= n <= MAX_DAY:
        raise argparse.ArgumentTypeError(
            f"day must be between {MIN_DAY} and {MAX_DAY}, got {n}"
        )
    return n


def main():
    parser = argparse.ArgumentParser(description="Advent of Code 2026 solutions")
    parser.add_argument(
        "day", type=day_number, help=f"day to run ({MIN_DAY}-{MAX_DAY})"
    )
    parser.add_argument(
        "part", type=int, choices=(1, 2), help="puzzle part to run (1 or 2)"
    )
    parser.add_argument("input", type=Path, help="path to the puzzle input file")
    args = parser.parse_args()

    module_name = f"adventofcode2026.days.day{args.day:02d}.part{args.part}.solver"
    func_name = f"day{args.day}"
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError:
        parser.error(
            f"no solver found for day {args.day} part {args.part} ({module_name})"
        )
    solver = getattr(module, func_name, None)
    if solver is None:
        parser.error(f"{module_name} has no function {func_name}()")

    try:
        with open(args.input, encoding="utf-8") as input_file:
            input = input_file.read()
    except OSError as e:
        parser.error(f"cannot read input file: {e}")

    print(f"day {args.day} part {args.part} solution:")
    print(solver(input))
