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

    list1 = part1(example_data)
    list2 = [16, 11, 30, 35]

    assert isinstance(list1, list), "Returns should be a list"
    assert list1 == list2, f"2 Lists are not the same: {list1} != {list2}"


def test_part2():
    try:
        example_data = read_example(part=2, folder=EXAMPLE_DIR)
    except ExampleNotFoundError as error:
        pytest.skip(str(error))

    list1 = part2(example_data)
    list2 = [32, 33, 55, 103]

    assert isinstance(list1, list), "Returns should be a list"
    assert list1 == list2, f"2 Lists are not the same: {list1} != {list2}"
