from utils.io import aoc_runner


def min_instructions_for_line(bar_code: str) -> int:
    n = len(bar_code)

    for k in range(1, n + 1):
        is_valid = True

        for r in range(k):
            seen_color = None

            for i in range(r, n, k):
                ch = bar_code[i]

                if ch != "?":
                    if seen_color is None:
                        seen_color = ch
                    elif seen_color != ch:
                        is_valid = False
                        break

            if not is_valid:
                break

        if is_valid:
            return k

    return n


def part1(data: str):
    total = 0
    for line in data.splitlines():
        bar_code = line.strip()
        if len(line):
            total += min_instructions_for_line(bar_code)

    return total


def part2(data: str):
    pass


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
