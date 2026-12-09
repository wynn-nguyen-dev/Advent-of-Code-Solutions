from utils.io import aoc_runner


def part1(data: str, **kwargs) -> int:
    # TODO: Implement Part 1
    nums = [*(-int(a[1:]) if a[0] == "L" else int(a[1:]) for a in data.splitlines())]

    position = 50
    cnt = 0

    for num in nums:
        position += num
        position %= 100  # ! Only Python mod is positive return

        if not position:
            cnt += 1

    return cnt


def part2(data: str, **kwargs) -> int:
    # TODO: Implement Part 2
    return len(data) * 2


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
