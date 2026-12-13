from utils.io import aoc_runner


def parse_input(data: str) -> tuple[str, int, int]:
    seed = ""
    start = 0
    length = 0

    for line in data.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("Seed:"):
            seed = line.split(":", 1)[1].strip()
        elif line.startswith("Password start:"):
            start = int(line.split(":", 1)[1].strip())
        elif line.startswith("Password length:"):
            length = int(line.split(":", 1)[1].strip())

    return seed, start, length


def part1(data: str, **kwargs) -> str:
    seed, start, length = parse_input(data)
    target_len = start - 1 + length

    chars = list(seed)
    step = 1

    while len(chars) < target_len:
        idx = step - 1
        reversed_slice = chars[idx : idx + step][::-1]
        chars.extend(reversed_slice)
        step += 1

    return "".join(chars[start - 1 : target_len])


def part2(data: str, **kwargs):
    pass


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
