from pathlib import Path

import pytest

from utils.io import read_examples

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent

# Add expected answers here.
# Keys must match filenames inside the examples/ directory.
EXPECTED_P1 = {
    "p1_01.txt": 16,
    "p1_02.txt": 11,
    "p1_03.txt": 30,
    "p1_04.txt": 35,
}

EXPECTED_P2 = {
    "p2_01.txt": 32,
    "p2_02.txt": 33,
    "p2_03.txt": 55,
    "p2_04.txt": 103,
}


def _load_params(part, expected_answers):
    if not expected_answers:
        return []

    examples = read_examples(part, EXAMPLE_DIR)

    params = []
    for name, data in examples:
        if name in expected_answers:
            params.append(pytest.param(data, expected_answers[name], id=name))

    return params


@pytest.mark.parametrize("data, expected", _load_params(1, EXPECTED_P1))
def test_part1(data, expected):
    assert part1(data) == expected


@pytest.mark.parametrize("data, expected", _load_params(2, EXPECTED_P2))
def test_part2(data, expected):
    assert part2(data) == expected
