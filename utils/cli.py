from __future__ import annotations

import argparse

from utils.commands import create, run, scaffold


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aoc",
        description="Advent of Code CLI.",
    )

    parser.set_defaults(
        handler=run.handle,
        year=None,
        day=None,
        mode="example",
        part=None,
    )

    subparsers = parser.add_subparsers(dest="command")

    run.register(subparsers)
    create.register(subparsers)
    scaffold.register(subparsers)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        args.handler(args)
    except (ValueError, FileNotFoundError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
