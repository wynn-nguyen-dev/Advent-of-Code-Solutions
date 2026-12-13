from pathlib import Path

import pytest

from utils.io import read_examples

from .main import part1, part2

EXAMPLE_DIR = Path(__file__).parent

EXPECTED_P1 = {
    "p1_01.txt": "dceacbed",
}

EXPECTED_P2 = {
    "p1_01.txt": "edebcaac",
}


def _load_params(part, expected_answers):
    if not expected_answers:
        return []

    examples = read_examples(part, EXAMPLE_DIR)

    return [
        pytest.param(data, expected_answers[name], id=name)
        for name, data in examples
        if name in expected_answers
    ]


@pytest.mark.parametrize("data, expected", _load_params(1, EXPECTED_P1))
def test_part1(data, expected):
    assert part1(data) == expected


@pytest.mark.parametrize("data, expected", _load_params(2, EXPECTED_P2))
def test_part2(data, expected):
    assert part2(data) == expected
