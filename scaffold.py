import argparse
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------

MAIN_TEMPLATE = """from utils.io import aoc_runner


def part1(data: str) -> int:
    # TODO: Implement Part 1
    return len(data.splitlines())


def part2(data: str) -> int:
    # TODO: Implement Part 2
    return len(data) * 2


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
"""


TEST_TEMPLATE = """from pathlib import Path

import pytest

from utils.io import ExampleNotFoundError, read_example

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent


def test_part1():
    try:
        example_data = read_example(part=1, folder=EXAMPLE_DIR)
    except ExampleNotFoundError as error:
        pytest.skip(str(error))

    assert part1(example_data) == 3


def test_part2():
    try:
        example_data = read_example(part=2, folder=EXAMPLE_DIR)
    except ExampleNotFoundError as error:
        pytest.skip(str(error))

    assert part2(example_data) == 34
"""


# ---------------------------------------------------------------------------
# Scaffold
# ---------------------------------------------------------------------------


def parse_args() -> argparse.Namespace:
    now = datetime.now()

    default_year = now.year
    default_day = min(now.day, 25) if now.month == 12 else 1

    parser = argparse.ArgumentParser(
        description="Generate Advent of Code solution scaffold."
    )

    parser.add_argument(
        "-y",
        "--year",
        type=int,
        default=default_year,
        help=f"Year (default: {default_year})",
    )

    parser.add_argument(
        "-d",
        "--day",
        type=int,
        default=default_day,
        help=f"Day 1-25 (default: {default_day})",
    )

    args = parser.parse_args()

    if args.year < 2015:
        parser.error("Year must be 2015 or later.")

    if not 1 <= args.day <= 25:
        parser.error("Day must be between 1 and 25.")

    return args


def create_scaffold() -> None:
    args = parse_args()

    year_dir = ROOT / str(args.year)
    day_dir = year_dir / f"day{args.day:02d}"

    if day_dir.exists():
        print(f"Directory already exists: {day_dir}")
        return

    # Create year and day directories.
    year_dir.mkdir(parents=True, exist_ok=True)
    day_dir.mkdir()

    # Create package files.
    (year_dir / "__init__.py").touch(exist_ok=True)
    (day_dir / "__init__.py").touch()

    # Create example files.
    (day_dir / "example_p1.txt").touch()
    (day_dir / "example_p2.txt").touch()

    # Create input files.
    (day_dir / "input_p1.txt").touch()
    (day_dir / "input_p2.txt").touch()

    # Create solution and test files.
    (day_dir / "main.py").write_text(
        MAIN_TEMPLATE,
        encoding="utf-8",
    )

    (day_dir / "test.py").write_text(
        TEST_TEMPLATE,
        encoding="utf-8",
    )

    print(f"Created scaffold: {args.year}/day{args.day:02d}/")
    print(
        f"""
{args.year}/
├── __init__.py
└── day{args.day:02d}/
    ├── __init__.py
    ├── main.py
    ├── test.py
    ├── example_p1.txt
    ├── example_p2.txt
    ├── input_p1.txt
    └── input_p2.txt
"""
    )


if __name__ == "__main__":
    create_scaffold()
