from __future__ import annotations

import argparse
import inspect
import os
import time
from collections.abc import Callable
from functools import wraps
from pathlib import Path
from typing import Literal

import requests
from colorama import Fore, Style, init
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Terminal
# ---------------------------------------------------------------------------


class Colors:
    HEADER = Fore.CYAN + Style.BRIGHT
    MODE = Fore.MAGENTA
    PART = Fore.BLUE + Style.BRIGHT
    RESULT = Fore.GREEN + Style.BRIGHT
    WARNING = Fore.YELLOW + Style.BRIGHT
    ERROR = Fore.RED + Style.BRIGHT
    INFO = Fore.WHITE
    MUTED = Fore.LIGHTBLACK_EX
    FOOTER = Fore.CYAN


init(autoreset=True)

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


# ---------------------------------------------------------------------------
# Exceptions
# ---------------------------------------------------------------------------


class AoCError(Exception):
    """Base exception for Advent of Code utilities."""


class InputNotFoundError(AoCError):
    """Raised when puzzle input cannot be found or downloaded."""


class ExampleNotFoundError(AoCError):
    """Raised when example inputs cannot be found or are empty."""


# ---------------------------------------------------------------------------
# File helpers
# ---------------------------------------------------------------------------


def _get_year_day_folder(func: Callable) -> Path:
    """Get the directory containing the decorated main.py."""
    return Path(inspect.getfile(func)).resolve().parent


def _validate_part(part: int) -> None:
    if part not in (1, 2):
        raise ValueError("Part must be 1 or 2.")


def _read_file(path: Path) -> str:
    """Read a UTF-8 file while preserving internal whitespace."""
    if not path.is_file():
        raise InputNotFoundError(f"File not found: {path}")

    return path.read_text(encoding="utf-8").rstrip("\n")


# ---------------------------------------------------------------------------
# Examples
# ---------------------------------------------------------------------------


def read_examples(part: int, folder: Path) -> list[tuple[str, str]]:
    """
    Read all example inputs for a puzzle part.

    New layout:
        examples/
        ├── p1_01.txt
        ├── p1_02.txt
        ├── p2_01.txt
        └── p2_02.txt

    Legacy layout:
        example_p1.txt
        example_p2.txt

    Part 2 falls back to Part 1 examples when no Part 2 examples exist.

    Returns:
        A list of (filename, input_data) tuples.
    """
    _validate_part(part)
    folder = Path(folder)

    examples_dir = folder / "examples"

    # Prefer the new examples layout.
    matching_files = []

    if examples_dir.is_dir():
        matching_files = sorted(
            path for path in examples_dir.glob(f"p{part}_*.txt") if path.is_file()
        )

        # Part 2 can reuse Part 1 examples.
        if not matching_files and part == 2:
            matching_files = sorted(
                path for path in examples_dir.glob("p1_*.txt") if path.is_file()
            )

    # Fall back to legacy example files.
    if not matching_files:
        legacy_path = folder / f"example_p{part}.txt"

        if legacy_path.is_file():
            matching_files = [legacy_path]

        elif part == 2:
            fallback_path = folder / "example_p1.txt"

            if fallback_path.is_file():
                matching_files = [fallback_path]

    if not matching_files:
        raise ExampleNotFoundError(f"No examples found for Part {part} in {folder}")

    examples = []

    for path in matching_files:
        data = path.read_text(encoding="utf-8").rstrip("\n")

        if not data.strip():
            raise ExampleNotFoundError(f"Example file is empty: {path}")

        examples.append((path.name, data))

    return examples


# ---------------------------------------------------------------------------
# Real input
# ---------------------------------------------------------------------------


def read_input(part: int, folder: Path) -> str:
    """
    Read real input for a part.

    Priority:
        1. input_p{part}.txt
        2. input.txt (shared input)
        3. input_p1.txt (Part 2 fallback)
    """
    _validate_part(part)
    folder = Path(folder)

    candidates = [
        folder / f"input_p{part}.txt",
        folder / "input.txt",
    ]

    if part == 2:
        candidates.append(folder / "input_p1.txt")

    for path in candidates:
        if path.is_file():
            return _read_file(path)

    raise InputNotFoundError(f"No input file found for Part {part} in {folder}")


def _download_input(year: int, day: int) -> str:
    """Download puzzle input from Advent of Code."""
    session = os.getenv("AOC_SESSION")

    if not session:
        raise AoCError("Missing AOC_SESSION in .env")

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    try:
        response = requests.get(
            url,
            cookies={"session": session},
            timeout=30,
        )
        response.raise_for_status()

    except requests.RequestException as error:
        raise InputNotFoundError(f"Failed to download input: {error}") from error

    return response.text.rstrip("\n")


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
        input_path.write_text(data + "\n", encoding="utf-8")

        return data


# ---------------------------------------------------------------------------
# Submission
# ---------------------------------------------------------------------------


def _submit_answer(
    year: int,
    day: int,
    part: int,
    answer: object,
) -> None:
    """Submit an answer to Advent of Code."""
    session = os.getenv("AOC_SESSION")

    if not session:
        raise AoCError("Missing AOC_SESSION in .env")

    url = f"https://adventofcode.com/{year}/day/{day}/answer"

    try:
        response = requests.post(
            url,
            cookies={"session": session},
            data={
                "level": part,
                "answer": str(answer),
            },
            timeout=30,
        )
        response.raise_for_status()

    except requests.RequestException as error:
        raise AoCError(f"Failed to submit answer: {error}") from error

    print(f"\n{Colors.INFO}{response.text.strip()}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")

    parser.add_argument(
        "--mode",
        choices=["example", "input"],
        default="example",
        help="Choose example or real input (default: example).",
    )

    parser.add_argument(
        "--part",
        choices=["1", "2"],
        help="Run only a specific part (default: both).",
    )

    return parser.parse_args()


# ---------------------------------------------------------------------------
# Notes (extra info printed around the result)
# ---------------------------------------------------------------------------

_NOTES: dict[str, list[str]] = {"before": [], "after": []}


def note(
    message: str,
    icon: str = "💬",
    when: Literal["before", "after"] = "before",
) -> None:
    """
    Queue an extra line to show around the result.

    when="before": shown above ⭐ Result
    when="after":  shown below the timing line
    """
    if when not in _NOTES:
        raise ValueError("when must be 'before' or 'after'.")

    _NOTES[when].append(f"     {icon} {Colors.INFO}{message}")


def _clear_notes() -> None:
    for lines in _NOTES.values():
        lines.clear()


def _flush_notes(when: str) -> None:
    for line in _NOTES[when]:
        print(line)

    _NOTES[when].clear()


# ---------------------------------------------------------------------------
# Terminal output helpers
# ---------------------------------------------------------------------------


def _print_header(year: int, day: int, mode: str) -> None:
    mode_name = "Examples" if mode == "example" else "Real Input"

    print()
    print(f"{Colors.HEADER}╭─ 🎄 Advent of Code {year} · Day {day:02d}")
    print(f"{Colors.HEADER}├─ {Colors.MODE}🎁 Mode: {mode_name}")
    print(f"{Colors.HEADER}╰{'─' * 46}")


def _print_part_header(part: int) -> None:
    print()
    print(f"{Colors.PART}  ✦ Part {part}")
    print(f"{Colors.MUTED}  {'─' * 44}")


def _print_case_header(name: str) -> None:
    print(f"\n{Colors.INFO}  📦 {name}")


def _print_result(answer: object, elapsed: float) -> None:
    _flush_notes("before")
    print(f"     ⭐ Result: {Colors.RESULT}{answer}")
    print(f"     ⚡ {Colors.MUTED}{elapsed:.3f} ms")
    _flush_notes("after")


def _print_skipped(message: str) -> None:
    print(f"     {Colors.WARNING}⚠️  Skipped: {message}")


def _print_error(error: Exception) -> None:
    print(f"     {Colors.ERROR}❌ {type(error).__name__}: {error}")


def _print_part_summary(
    *,
    total: int,
    succeeded: int,
    failed: int,
) -> None:
    print(f"\n{Colors.MUTED}  {'─' * 44}")
    print(
        f"  {Colors.INFO}Cases: "
        f"{Colors.RESULT}{succeeded} passed"
        f"{Colors.INFO} / "
        f"{Colors.ERROR}{failed} failed"
        f"{Colors.INFO} / {total} total"
    )


def _print_footer() -> None:
    print()
    print(f"{Colors.HEADER}{'═' * 48}")
    print(f"{Colors.FOOTER}🎅 Merry Christmas & Happy Coding! ❄️")
    print()


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------


def aoc_runner(
    *,
    submit_p1: bool = False,
    submit_p2: bool = False,
):
    """
    Decorator that runs Part 1 and Part 2 automatically.

    Expected functions in the decorated module:
        part1(data: str)
        part2(data: str)
    """

    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            options = _parse_args()

            folder = _get_year_day_folder(func)

            try:
                year = int(folder.parent.name.removeprefix("y"))
                day = int(folder.name.removeprefix("d"))
            except ValueError as error:
                raise AoCError(
                    "Invalid puzzle directory. Expected layout: yYYYY/dDD/"
                ) from error

            namespace = func.__globals__
            parts = [int(options.part)] if options.part else [1, 2]

            _print_header(year, day, options.mode)

            for part in parts:
                solver = namespace.get(f"part{part}")

                _print_part_header(part)

                if not callable(solver):
                    _print_skipped("Solver not found.")
                    continue

                # -------------------------------------------------------
                # Example mode
                # -------------------------------------------------------

                if options.mode == "example":
                    try:
                        examples = read_examples(part, folder)

                    except ExampleNotFoundError as error:
                        _print_skipped(str(error))
                        continue

                    succeeded = 0
                    failed = 0
                    total = len(examples)

                    for index, (name, data) in enumerate(examples, start=1):
                        _print_case_header(f"Example {index:02d} · {name}")

                        try:
                            _clear_notes()
                            started_at = time.perf_counter()
                            answer = solver(data=data, mode=options.mode)
                            elapsed = (time.perf_counter() - started_at) * 1000

                            _print_result(answer, elapsed)
                            succeeded += 1

                        except Exception as error:  # noqa: BLE001
                            _clear_notes()
                            _print_error(error)
                            failed += 1

                    _print_part_summary(
                        total=total,
                        succeeded=succeeded,
                        failed=failed,
                    )

                    continue

                # -------------------------------------------------------
                # Real input mode
                # -------------------------------------------------------

                try:
                    data = _get_input(
                        year,
                        day,
                        part,
                        folder,
                    )

                    _clear_notes()
                    started_at = time.perf_counter()
                    answer = solver(data=data, mode=options.mode)
                    elapsed = (time.perf_counter() - started_at) * 1000

                    _print_result(answer, elapsed)

                    should_submit = (part == 1 and submit_p1) or (
                        part == 2 and submit_p2
                    )

                    if should_submit:
                        print(f"\n  {Colors.MODE}🚀 Submitting Part {part}...")
                        _submit_answer(
                            year,
                            day,
                            part,
                            answer,
                        )

                except (
                    InputNotFoundError,
                    AoCError,
                ) as error:
                    _clear_notes()
                    _print_skipped(str(error))

                except Exception as error:  # noqa: BLE001
                    _clear_notes()
                    _print_error(error)

            _print_footer()

            return func(*args, **kwargs)

        return wrapper

    return decorator
