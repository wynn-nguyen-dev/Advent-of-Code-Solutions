from __future__ import annotations

import argparse
import os
import re
import sys
from collections.abc import Callable, Iterable
from functools import wraps
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class AoCError(Exception):
    """Base exception for Advent of Code errors."""


class InputNotFoundError(AoCError):
    """Raised when puzzle input cannot be found or downloaded."""


class ExampleNotFoundError(AoCError):
    """Raised when an example input cannot be found."""


def _read_file(path: Path) -> str:
    """Read a UTF-8 file and remove trailing newline characters."""
    return path.read_text(encoding="utf-8").rstrip("\n")


def _validate_part(part: int) -> None:
    if part not in (1, 2):
        raise ValueError("Part must be 1 or 2.")


def _safe_filename(name: str) -> str:
    """Prevent example names from escaping the examples directory."""
    if Path(name).name != name or name in ("", ".", ".."):
        raise ValueError(f"Invalid example filename: {name}")

    return name


def read_example(
    part: int,
    folder: Path,
    name: str | None = None,
) -> str:
    """
    Read one example input.

    Legacy layout:
        example_p1.txt
        example_p2.txt

    New layout:
        examples/p1_01.txt
        examples/p1_02.txt
        examples/p2_01.txt

    If name is omitted, the first matching example is returned.
    Part 2 falls back to Part 1 examples when no Part 2 example exists.
    """
    _validate_part(part)
    folder = Path(folder)

    if name is not None:
        filename = _safe_filename(name)

        candidates = [
            folder / "examples" / filename,
            folder / filename,
        ]

        for path in candidates:
            if path.is_file():
                return _read_file(path)

        raise ExampleNotFoundError(f"Example file not found: {filename}")

    examples_dir = folder / "examples"

    if examples_dir.is_dir():
        matching_files = sorted(examples_dir.glob(f"p{part}_*.txt"))

        if not matching_files and part == 2:
            matching_files = sorted(examples_dir.glob("p1_*.txt"))

        if matching_files:
            return _read_file(matching_files[0])

    # Legacy layout fallback.
    legacy_path = folder / f"example_p{part}.txt"

    if legacy_path.is_file():
        return _read_file(legacy_path)

    if part == 2:
        fallback_path = folder / "example_p1.txt"

        if fallback_path.is_file():
            return _read_file(fallback_path)

    raise ExampleNotFoundError(f"No example found for Part {part} in {folder}")


def read_examples(
    names: Iterable[str],
    folder: Path,
) -> list[tuple[str, str]]:
    """
    Read multiple examples by explicit filenames.

    Returns:
        A list of (filename, input_data) tuples.
    """
    folder = Path(folder)
    examples_dir = folder / "examples"
    examples = []

    for name in names:
        filename = _safe_filename(name)
        path = examples_dir / filename

        if not path.is_file():
            raise ExampleNotFoundError(f"Example file not found: {path}")

        examples.append((filename, _read_file(path)))

    return examples


def read_input(part: int, folder: Path) -> str:
    """
    Read puzzle input.

    Priority:
        1. input_p{part}.txt
        2. input.txt
    """
    _validate_part(part)
    folder = Path(folder)

    specific_path = folder / f"input_p{part}.txt"

    if specific_path.is_file():
        return _read_file(specific_path)

    shared_path = folder / "input.txt"

    if shared_path.is_file():
        return _read_file(shared_path)

    raise InputNotFoundError(f"No input found for Part {part} in {folder}")


def _download_input(year: int, day: int) -> str:
    """Download puzzle input using the AOC_SESSION environment variable."""
    session = os.getenv("AOC_SESSION")

    if not session:
        raise InputNotFoundError("AOC_SESSION environment variable is not set.")

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    request = Request(
        url,
        headers={
            "Cookie": f"session={session}",
            "User-Agent": "AdventOfCode-Python-Runner",
        },
    )

    try:
        with urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8").rstrip("\n")

    except HTTPError as error:
        raise InputNotFoundError(
            f"Failed to download input: HTTP {error.code}"
        ) from error

    except URLError as error:
        raise InputNotFoundError(
            f"Failed to connect to Advent of Code: {error.reason}"
        ) from error


def _get_input(
    year: int,
    day: int,
    part: int,
    folder: Path,
) -> str:
    """Read a local input or download and cache the shared input."""
    try:
        return read_input(part, folder)

    except InputNotFoundError:
        data = _download_input(year, day)

        # Downloaded input is shared by both parts.
        input_path = Path(folder) / "input.txt"
        input_path.parent.mkdir(parents=True, exist_ok=True)
        input_path.write_text(data + "\n", encoding="utf-8")

        return data


def _submit_answer(
    year: int,
    day: int,
    part: int,
    answer: object,
) -> str:
    """Submit an answer to Advent of Code."""
    session = os.getenv("AOC_SESSION")

    if not session:
        raise AoCError("AOC_SESSION environment variable is not set.")

    url = f"https://adventofcode.com/{year}/day/{day}/answer"

    payload = urlencode(
        {
            "level": part,
            "answer": str(answer),
        }
    ).encode("utf-8")

    request = Request(
        url,
        data=payload,
        headers={
            "Cookie": f"session={session}",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "AdventOfCode-Python-Runner",
        },
    )

    try:
        with urlopen(request, timeout=30) as response:
            html = response.read().decode("utf-8")

    except HTTPError as error:
        raise AoCError(f"Failed to submit answer: HTTP {error.code}") from error

    except URLError as error:
        raise AoCError(f"Failed to submit answer: {error.reason}") from error

    match = re.search(
        r"<article><p>(.*?)</p></article>",
        html,
        re.DOTALL,
    )

    if match:
        return re.sub(r"<.*?>", "", match.group(1)).strip()

    return "Submission response received."


def aoc_runner(
    submit_p1: bool = False,
    submit_p2: bool = False,
) -> Callable:
    """
    Decorator that adds an Advent of Code command-line runner.

    Usage:
        @aoc_runner()
        def main():
            pass

    Commands:
        python -m y2026.d01.main
        python -m y2026.d01.main --mode example
        python -m y2026.d01.main --part 1
        python -m y2026.d01.main --mode example --part 2
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            parser = argparse.ArgumentParser(description="Advent of Code runner")

            parser.add_argument(
                "--mode",
                choices=("example", "input"),
                default="input",
                help="Choose between example and puzzle input.",
            )

            parser.add_argument(
                "--part",
                choices=("1", "2", "all"),
                default="all",
                help="Choose which puzzle part to run.",
            )

            options = parser.parse_args()

            # Get the module that defines the decorated main function.
            module = sys.modules[func.__module__]

            if not getattr(module, "__file__", None):
                raise AoCError("Could not determine the current module path.")

            module_file = module.__file__

            if module_file is None:
                raise AoCError("Could not determine the current module path.")

            folder = Path(module_file).resolve().parent

            # Expected directory layout: yYYYY/dDD/
            day_match = re.fullmatch(r"d(\d{1,2})", folder.name)
            year_match = re.fullmatch(r"y(\d{4})", folder.parent.name)

            if not day_match or not year_match:
                raise AoCError(
                    "Could not determine year/day from directory. "
                    "Expected layout: yYYYY/dDD/"
                )

            year = int(year_match.group(1))
            day = int(day_match.group(1))

            solvers = {
                1: (module.part1, submit_p1),
                2: (module.part2, submit_p2),
            }

            selected_parts = (1, 2) if options.part == "all" else (int(options.part),)

            for part in selected_parts:
                solver, should_submit = solvers[part]

                try:
                    if options.mode == "example":
                        data = read_example(part, folder)
                    else:
                        data = _get_input(
                            year,
                            day,
                            part,
                            folder,
                        )

                    answer = solver(data)

                    print(f"Part {part}: {answer}")

                    if options.mode == "input" and should_submit:
                        result = _submit_answer(
                            year,
                            day,
                            part,
                            answer,
                        )

                        print(f"Submission: {result}")

                except AoCError as error:
                    print(f"Part {part}: {error}")

            return func(*args, **kwargs)

        return wrapper

    return decorator
