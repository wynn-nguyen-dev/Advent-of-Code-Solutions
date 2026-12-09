from __future__ import annotations

import argparse
import re

from utils.paths import ROOT_DIR, get_day_dir


def create_file(path) -> None:
    if path.exists():
        print(f"Skipped: {path.relative_to(ROOT_DIR)} (already exists)")
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()

    print(f"Created: {path.relative_to(ROOT_DIR)}")


def get_next_example_number(examples_dir, part: int) -> int:
    pattern = re.compile(rf"p{part}_(\d+)\.txt")

    numbers = []

    if examples_dir.is_dir():
        for path in examples_dir.iterdir():
            match = pattern.fullmatch(path.name)

            if match and path.is_file():
                numbers.append(int(match.group(1)))

    return max(numbers, default=0) + 1


def handle_input(args: argparse.Namespace) -> None:
    day_dir = get_day_dir(args.year, args.day)
    create_file(day_dir / "input.txt")


def handle_example(args: argparse.Namespace) -> None:
    day_dir = get_day_dir(args.year, args.day)
    examples_dir = day_dir / "examples"

    number = get_next_example_number(examples_dir, args.part)
    filename = f"p{args.part}_{number:02d}.txt"

    create_file(examples_dir / filename)


def register(subparsers) -> None:
    parser = subparsers.add_parser(
        "create",
        help="Create input or example files.",
        description="Create Advent of Code input and example files.",
    )

    commands = parser.add_subparsers(
        dest="create_command",
        required=True,
    )

    # create input
    input_parser = commands.add_parser(
        "input",
        help="Create input.txt.",
    )

    input_parser.add_argument(
        "year",
        type=int,
        nargs="?",
        default=None,
        help="Puzzle year (default: current year).",
    )

    input_parser.add_argument(
        "day",
        type=int,
        nargs="?",
        default=None,
        help="Puzzle day (default: current day).",
    )

    input_parser.set_defaults(handler=handle_input)

    # create example
    example_parser = commands.add_parser(
        "example",
        help="Create an example input file.",
    )

    example_parser.add_argument(
        "year",
        type=int,
        nargs="?",
        default=None,
        help="Puzzle year (default: current year).",
    )

    example_parser.add_argument(
        "day",
        type=int,
        nargs="?",
        default=None,
        help="Puzzle day (default: current day).",
    )

    example_parser.add_argument(
        "--part",
        "-p",
        type=int,
        choices=(1, 2),
        default=1,
        help="Puzzle part (default: 1).",
    )

    example_parser.set_defaults(handler=handle_example)
