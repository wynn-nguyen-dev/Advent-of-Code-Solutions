from pathlib import Path

import pytest

from utils.io import read_examples

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent

# Add expected answers here.
# Keys must match filenames inside the examples/ directory.
EXPECTED_P1 = {
    "p1_01.txt": 1,
    "p1_02.txt": 1,
    "p1_03.txt": 1,
    "p1_04.txt": 1,
    "p1_05.txt": 2,
    "p1_06.txt": 2,
    "p1_07.txt": 2,
    "p1_08.txt": 2,
    "p1_09.txt": 5,
    "p1_10.txt": 30,
}

EXPECTED_P2 = {
    "p1_01.txt": 1,
    "p2_01.txt": 1,
    "p2_02.txt": 1,
    "p2_03.txt": 1,
    "p2_04.txt": 6,
    "p2_05.txt": 6,
    "p2_06.txt": 5,
    "p2_07.txt": 196,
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
