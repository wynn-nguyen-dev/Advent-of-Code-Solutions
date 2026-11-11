from utils.io import aoc_runner


def part1(data: str) -> int:
    # TODO: Implement Part 1
    return len(data.splitlines())


def part2(data: str) -> int:
    # TODO: Implement Part 2
    return len(data) * 2


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
