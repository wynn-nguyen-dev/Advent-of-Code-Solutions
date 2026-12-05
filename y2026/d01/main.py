from utils.io import aoc_runner


def part1(data: str) -> int:
    raw_ids = data.splitlines()
    ids = list(map(int, raw_ids))

    from collections import Counter

    counts = Counter(ids)

    top_3 = counts.most_common(3)

    from math import prod

    result = prod(key for key, _ in top_3)

    return result


def part2(data: str) -> int:
    raw_ids = data.splitlines()
    ids = list(map(int, raw_ids))

    from collections import Counter

    counts = Counter(ids)

    import heapq

    bottom_3 = heapq.nsmallest(3, counts.items(), key=lambda x: x[1])

    from math import prod

    result = prod(key for key, _ in bottom_3)

    return result


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
