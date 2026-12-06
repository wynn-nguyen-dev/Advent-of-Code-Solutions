from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

ROOT_DIR = Path(__file__).parent


MAIN_TEMPLATE = """from utils.io import aoc_runner


def part1(data: str):
    pass


def part2(data: str):
    pass


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
"""


TEST_TEMPLATE = """from pathlib import Path

import pytest

from utils.io import read_examples

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent

# Add expected answers here.
# Keys must match filenames inside the examples/ directory.
EXPECTED_P1 = {
    # "p1_01.txt": 42,
}

EXPECTED_P2 = {
    # "p2_01.txt": 123,
}


def _load_params(part, expected_answers):
    if not expected_answers:
        return []

    examples = read_examples(part, EXAMPLE_DIR)

    params = []
    for name, data in examples:
        if name in expected_answers:
            params.append(pytest.param(data, expected_answers[name], id=name))

    return params


@pytest.mark.parametrize("data, expected", _load_params(1, EXPECTED_P1))
def test_part1(data, expected):
    assert part1(data) == expected


@pytest.mark.parametrize("data, expected", _load_params(2, EXPECTED_P2))
def test_part2(data, expected):
    assert part2(data) == expected
"""


def create_file(path: Path, content: str = "") -> None:
    """Create a file only if it does not already exist."""
    if path.exists():
        print(f"Skipped: {path}")
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Created: {path}")


def scaffold(year: int, day: int) -> None:
    MIN_YEAR = 2015
    MAX_YEAR = date.today().year

    if not MIN_YEAR <= year <= MAX_YEAR:
        raise ValueError(f"Year must be between {MIN_YEAR} and {MAX_YEAR}.")

    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    day_dir = ROOT_DIR / f"y{year}" / f"d{day:02d}"

    day_dir.mkdir(parents=True, exist_ok=True)

    create_file(day_dir / "__init__.py")
    create_file(day_dir / "main.py", MAIN_TEMPLATE)
    create_file(day_dir / "test.py", TEST_TEMPLATE)

    # Shared input for both parts.
    create_file(day_dir / "input.txt")

    # Examples use the flat naming convention:
    # examples/p1_01.txt
    # examples/p2_01.txt
    (day_dir / "examples").mkdir(exist_ok=True)

    print(f"\nScaffold ready: {day_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Create an Advent of Code day.")

    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)

    args = parser.parse_args()

    scaffold(args.year, args.day)


if __name__ == "__main__":
    main()
