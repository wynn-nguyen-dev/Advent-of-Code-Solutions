from pathlib import Path

import pytest

from utils.io import ExampleNotFoundError, read_example

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent


def test_part1():
    try:
        example_data = read_example(part=1, folder=EXAMPLE_DIR)
    except ExampleNotFoundError as error:
        pytest.skip(str(error))

    assert part1(example_data) == 186_276


def test_part2():
    try:
        example_data = read_example(part=2, folder=EXAMPLE_DIR)
    except ExampleNotFoundError as error:
        pytest.skip(str(error))

    assert part2(example_data) == 193_050
