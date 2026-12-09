from __future__ import annotations

import argparse
import runpy
import sys

from utils.paths import ROOT_DIR, get_day_dir


def handle(args: argparse.Namespace) -> None:
    day_dir = get_day_dir(args.year, args.day)
    target = day_dir / "main.py"

    if not target.is_file():
        raise FileNotFoundError(f"Solution not found: {target.relative_to(ROOT_DIR)}")

    root = str(ROOT_DIR)

    if root not in sys.path:
        sys.path.insert(0, root)

    sys.argv = [str(target), "--mode", args.mode]

    if args.part:
        sys.argv.extend(["--part", args.part])

    runpy.run_path(str(target), run_name="__main__")


def register(subparsers) -> None:
    parser = subparsers.add_parser(
        "run",
        help="Run an Advent of Code solution.",
        description="Run a solution using example or puzzle input.",
    )

    parser.add_argument(
        "year",
        type=int,
        nargs="?",
        default=None,
        help="Puzzle year (default: current year).",
    )

    parser.add_argument(
        "day",
        type=int,
        nargs="?",
        default=None,
        help="Puzzle day (default: current day).",
    )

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
        default=None,
        help="Puzzle part (default: both).",
    )

    parser.set_defaults(handler=handle)
