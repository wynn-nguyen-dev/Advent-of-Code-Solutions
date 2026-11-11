from utils.io import aoc_runner


def part1(data: str) -> int:
    # Viết code xử lý logic cho Part 1 ở đây
    return len(data.splitlines())


def part2(data: str) -> int:
    # Viết code xử lý logic cho Part 2 ở đây
    return len(data) * 2


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
