from utils.io import aoc_runner


def min_instructions_for_line(bar_code: str) -> int:
    n = len(bar_code)

    for k in range(1, n + 1):
        ok = True

        for r in range(k):
            colors = set(bar_code[r:n:k]) - {"?"}
            if len(colors) > 1:
                ok = False
                break

        if ok:
            return k

    return n


def part1(data: str, **kwargs):
    total = 0

    for line in data.splitlines():
        bar_code = line.strip()
        if bar_code:
            total += min_instructions_for_line(bar_code)

    return total


def part2(data: str, **kwargs):
    giant_barcode = "".join(data.split())

    return min_instructions_for_line(giant_barcode)


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
