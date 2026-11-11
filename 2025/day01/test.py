from utils.io import read_example

from .main import part1, part2


def test_part1():
    example_data = read_example(part=1)  # Đọc đúng file example_p1.txt
    assert part1(example_data) == 3


def test_part2():
    example_data = read_example(
        part=2
    )  # Đọc file example_p2.txt (hoặc p1 nếu p2 không có)
    assert part2(example_data) == 34
