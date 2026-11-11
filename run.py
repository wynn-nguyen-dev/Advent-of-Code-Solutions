import argparse
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="Advent of Code runner")

    parser.add_argument(
        "solution",
        metavar="YEAR/DAY",
        help="Path to the solution directory (e.g. 2025/day01)",
    )

    parser.add_argument(
        "--mode",
        choices=["example", "input"],
        default="example",
    )

    parser.add_argument(
        "--part",
        choices=["1", "2"],
    )

    args = parser.parse_args()

    target = ROOT / args.solution / "main.py"

    if not target.is_file():
        parser.error(f"Solution not found: {target}")

    sys.path.insert(0, str(ROOT))

    sys.argv = [
        str(target),
        "--mode",
        args.mode,
    ]

    if args.part:
        sys.argv.extend(["--part", args.part])

    runpy.run_path(str(target), run_name="__main__")


if __name__ == "__main__":
    main()
