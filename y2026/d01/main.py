from collections import Counter
from math import prod

from utils.io import aoc_runner


def _to_ids(data: str) -> list[int]:
    raw_ids = data.splitlines()
    ids = list(map(int, raw_ids))

    return ids


def part1(data: str, **kwargs) -> int:
    ids = _to_ids(data)

    counter = Counter(ids)

    top_3 = counter.most_common(3)

    result = prod(key for key, _ in top_3)

    return result


def part2(data: str, **kwargs) -> int:
    ids = _to_ids(data)

    counter = Counter(ids)

    import heapq

    bottom_3 = heapq.nsmallest(3, counter.items(), key=lambda x: x[1])

    result = prod(key for key, _ in bottom_3)

    return result


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
