from __future__ import annotations

import argparse
import runpy
import sys
from datetime import date
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent


def get_day_dir(year: int, day: int) -> Path:
    if not 2015 <= year <= date.today().year:
        raise ValueError("Invalid year.")

    if not 1 <= day <= 25:
        raise ValueError("Day must be between 1 and 25.")

    return ROOT_DIR / f"y{year}" / f"d{day:02d}"


def run_solution(
    year: int,
    day: int,
    mode: str,
    part: str | None,
) -> None:
    day_dir = get_day_dir(year, day)
    target = day_dir / "main.py"

    if not target.is_file():
        raise FileNotFoundError(f"Solution not found: {target.relative_to(ROOT_DIR)}")

    sys.path.insert(0, str(ROOT_DIR))

    sys.argv = [str(target), "--mode", mode]

    if part:
        sys.argv.extend(["--part", part])

    runpy.run_path(str(target), run_name="__main__")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")

    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)

    parser.add_argument(
        "--mode",
        "-m",
        choices=("example", "input"),
        default="example",
        help="Input mode (default: example).",
    )

    parser.add_argument(
        "--part",
        "-p",
        choices=("1", "2"),
        help="Puzzle part (default: both).",
    )

    args = parser.parse_args()

    try:
        run_solution(
            args.year,
            args.day,
            args.mode,
            args.part,
        )
    except (ValueError, FileNotFoundError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
