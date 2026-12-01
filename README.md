# Advent of Code 2026 - Python Solutions

Welcome to my Advent of Code 2026 project! This repository contains my Python solutions to the challenges presented in [Advent of Code](https://adventofcode.com/2026) for the year 2026.

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Running a day

Use the `adventofcode2026` command with the day number, the part (`1` or `2`) and the path to your puzzle input:

```sh
uv run adventofcode2026 <day> <part> <input-file>
```

For example, to run part 1 of day 1:

```sh
uv run adventofcode2026 1 1 src/adventofcode2026/inputs/day01.txt
```

Run `uv run adventofcode2026 --help` to see all options.

## Project structure

```
src/adventofcode2026/
├── main.py                  # command-line entry point
├── inputs/
│   └── dayXX.txt            # puzzle inputs
└── days/
    └── dayXX/
        ├── part1/solver.py  # defines solver(input: str)
        └── part2/solver.py
```
