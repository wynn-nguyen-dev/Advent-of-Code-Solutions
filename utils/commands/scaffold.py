from __future__ import annotations

import argparse
import shutil

from utils.paths import ROOT_DIR, get_day_dir

TEMPLATE_DIR = ROOT_DIR / "templates" / "scaffold"


def copy_template(source, destination) -> None:
    if destination.exists():
        print(f"Skipped: {destination.relative_to(ROOT_DIR)} (already exists)")
        return

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    print(f"Created: {destination.relative_to(ROOT_DIR)}")


def create_file(path) -> None:
    if path.exists():
        print(f"Skipped: {path.relative_to(ROOT_DIR)} (already exists)")
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()

    print(f"Created: {path.relative_to(ROOT_DIR)}")


def handle(args: argparse.Namespace) -> None:
    day_dir = get_day_dir(args.year, args.day)

    day_dir.mkdir(parents=True, exist_ok=True)

    create_file(day_dir / "__init__.py")

    copy_template(
        TEMPLATE_DIR / "main.py",
        day_dir / "main.py",
    )

    copy_template(
        TEMPLATE_DIR / "test.py",
        day_dir / "test.py",
    )

    create_file(day_dir / "input.txt")

    (day_dir / "examples").mkdir(exist_ok=True)

    print(f"\nScaffold ready: {day_dir.relative_to(ROOT_DIR)}")


def register(subparsers) -> None:
    parser = subparsers.add_parser(
        "scaffold",
        help="Create an Advent of Code day structure.",
        description="Generate the initial files for an Advent of Code day.",
    )

    parser.add_argument("year", type=int, nargs="?", default=None)
    parser.add_argument("day", type=int, nargs="?", default=None)

    parser.set_defaults(handler=handle)
