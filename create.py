from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent


def get_day_dir(year: int, day: int) -> Path:
    MIN_YEAR = 2015
    MAX_YEAR = date.today().year

    if not MIN_YEAR <= year <= MAX_YEAR:
        raise ValueError(f"Year must be between {MIN_YEAR} and {MAX_YEAR}.")

    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    return ROOT_DIR / f"y{year}" / f"d{day:02d}"


def create_file(path: Path) -> None:
    if path.exists():
        print(f"Skipped: {path.relative_to(ROOT_DIR)} (already exists)")
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()

    print(f"Created: {path.relative_to(ROOT_DIR)}")


def create_input(year: int, day: int) -> None:
    day_dir = get_day_dir(year, day)
    create_file(day_dir / "input.txt")


def get_next_example_number(examples_dir: Path, part: int) -> int:
    pattern = re.compile(rf"p{part}_(\d+)\.txt")

    numbers = []

    if examples_dir.is_dir():
        for path in examples_dir.iterdir():
            match = pattern.fullmatch(path.name)

            if match and path.is_file():
                numbers.append(int(match.group(1)))

    return max(numbers, default=0) + 1


def create_example(year: int, day: int, part: int) -> None:
    if part not in (1, 2):
        raise ValueError("Part must be 1 or 2.")

    day_dir = get_day_dir(year, day)
    examples_dir = day_dir / "examples"

    number = get_next_example_number(examples_dir, part)
    filename = f"p{part}_{number:02d}.txt"

    create_file(examples_dir / filename)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create Advent of Code input and example files."
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True,
    )

    # input command
    input_parser = subparsers.add_parser(
        "input",
        help="Create input.txt.",
    )

    input_parser.add_argument("year", type=int)
    input_parser.add_argument("day", type=int)

    # example command
    example_parser = subparsers.add_parser(
        "example",
        help="Create an example input file.",
    )

    example_parser.add_argument("year", type=int)
    example_parser.add_argument("day", type=int)

    example_parser.add_argument(
        "--part",
        "-p",
        type=int,
        choices=(1, 2),
        required=True,
        help="Puzzle part.",
    )

    args = parser.parse_args()

    try:
        if args.command == "input":
            create_input(args.year, args.day)

        elif args.command == "example":
            create_example(args.year, args.day, args.part)

    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
