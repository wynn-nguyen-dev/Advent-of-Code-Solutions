from pathlib import Path

import pytest

from utils.io import read_examples

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent

# Add expected answers here.
# Keys must match filenames inside the examples/ directory.
EXPECTED_P1 = {
    "p1_01.txt": [16],
    "p1_02.txt": [11],
    "p1_03.txt": [30],
    "p1_04.txt": [35],
}

EXPECTED_P2 = {
    "p2_01.txt": [32],
    "p2_02.txt": [33],
    "p2_03.txt": [55],
    "p2_04.txt": [103],
}


def _load_params(expected_answers):
    examples = read_examples(
        expected_answers.keys(),
        EXAMPLE_DIR,
    )

    return [
        pytest.param(
            data,
            expected_answers[name],
            id=name,
        )
        for name, data in examples
    ]


@pytest.mark.parametrize(
    "data, expected",
    _load_params(EXPECTED_P1),
)
def test_part1(data, expected):
    assert part1(data) == expected


@pytest.mark.parametrize(
    "data, expected",
    _load_params(EXPECTED_P2),
)
def test_part2(data, expected):
    assert part2(data) == expected
