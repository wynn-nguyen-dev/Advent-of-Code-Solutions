import argparse
import inspect
import os
from collections.abc import Callable
from pathlib import Path

import requests
from colorama import Fore, Style, init
from dotenv import load_dotenv


# Terminal colors
class Colors:
    HEADER = Fore.CYAN + Style.BRIGHT
    MODE = Fore.MAGENTA
    PART = Fore.BLUE + Style.BRIGHT
    RESULT = Fore.GREEN + Style.BRIGHT
    WARNING = Fore.YELLOW + Style.BRIGHT
    ERROR = Fore.RED + Style.BRIGHT
    INFO = Fore.WHITE
    FOOTER = Fore.CYAN


init(autoreset=True)

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")


class AoCError(Exception):
    """Base exception for Advent of Code utilities."""


class InputNotFoundError(AoCError):
    """Raised when an input file does not exist."""


class ExampleNotFoundError(AoCError):
    """Raised when an example file does not exist or is empty."""


def _get_year_day_folder(func: Callable) -> Path:
    """Get the directory containing the decorated main.py."""
    return Path(inspect.getfile(func)).resolve().parent


def _read_file(path: Path) -> str:
    """Read a text file while preserving internal whitespace."""
    if not path.is_file():
        raise InputNotFoundError(f"File not found: {path}")

    return path.read_text(encoding="utf-8").rstrip("\n")


def read_example(part: int, folder: Path) -> str:
    """
    Read example input for a part.

    Part 2 falls back to example_p1.txt if example_p2.txt
    does not exist.
    """
    path = folder / f"example_p{part}.txt"

    if part == 2 and not path.is_file():
        path = folder / "example_p1.txt"

    if not path.is_file():
        raise ExampleNotFoundError(f"Example file not found: {path}")

    data = _read_file(path)

    if not data.strip():
        raise ExampleNotFoundError(f"Example file is empty: {path}")

    return data


def read_input(part: int, folder: Path) -> str:
    """
    Read real input for a part.

    Part 2 falls back to input_p1.txt if input_p2.txt
    does not exist.
    """
    path = folder / f"input_p{part}.txt"

    if part == 2 and not path.is_file():
        path = folder / "input_p1.txt"

    return _read_file(path)


def _download_input(year: int, day: int) -> str:
    """Download puzzle input from Advent of Code."""
    session = os.getenv("AOC_SESSION")

    if not session:
        raise AoCError("Missing AOC_SESSION in .env")

    url = f"https://adventofcode.com/{year}/day/{day}/input"

    response = requests.get(
        url,
        cookies={"session": session},
        timeout=30,
    )
    response.raise_for_status()

    return response.text.rstrip("\n")


def _submit_answer(year: int, day: int, part: int, answer: object) -> None:
    """Submit an answer to Advent of Code."""
    session = os.getenv("AOC_SESSION")

    if not session:
        raise AoCError("Missing AOC_SESSION in .env")

    url = f"https://adventofcode.com/{year}/day/{day}/answer"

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

    print(response.text)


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


def aoc_runner(
    *,
    submit_p1: bool = False,
    submit_p2: bool = False,
):
    """
    Decorator that runs part1 and part2 automatically.

    Expected functions in the decorated module:
        part1(data: str)
        part2(data: str)
    """

    def decorator(func: Callable):
        def wrapper(*args, **kwargs):
            options = _parse_args()

            folder = _get_year_day_folder(func)
            year = int(folder.parent.name.replace("y", ""))
            day = int(folder.name.replace("d", ""))

            namespace = func.__globals__
            parts = [int(options.part)] if options.part else [1, 2]

            print(f"\n{Colors.HEADER}🎄 Advent of Code {year} - Day {day:02d}")
            print(f"{Colors.HEADER}{'=' * 40}")

            mode_name = "Example" if options.mode == "example" else "Real Input"
            print(f"🎁 Mode: {Colors.MODE}{mode_name}")

            for part in parts:
                solver = namespace.get(f"part{part}")

                print(f"\n{Colors.PART}--- Part {part} ---\n")

                if not callable(solver):
                    print(f"{Colors.WARNING}⚠️ Solver not found!")
                    continue

                try:
                    if options.mode == "example":
                        data = read_example(part, folder)
                    else:
                        input_path = folder / f"input_p{part}.txt"

                        if part == 2 and not input_path.exists():
                            input_path = folder / "input_p1.txt"

                        if input_path.exists():
                            data = _read_file(input_path)
                        else:
                            data = _download_input(year, day)

                    answer = solver(data)

                    print(f"⭐ Result: {Colors.RESULT}{answer}")

                    should_submit = options.mode == "input" and (
                        (part == 1 and submit_p1) or (part == 2 and submit_p2)
                    )

                    if should_submit:
                        _submit_answer(year, day, part, answer)

                except (
                    InputNotFoundError,
                    ExampleNotFoundError,
                    AoCError,
                ) as error:
                    print(f"{Colors.WARNING}⚠️ Skipped: {error}")

                except Exception as error:  # noqa: BLE001
                    print(f"{Colors.ERROR}❌ Error: {type(error).__name__}: {error}")

            print(f"\n{Colors.HEADER}{'=' * 40}")
            print(f"{Colors.FOOTER}🎅 Merry Christmas & Happy Coding! ❄️\n")

            return func(*args, **kwargs)

        return wrapper

    return decorator
