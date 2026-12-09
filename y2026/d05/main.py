from collections import deque

from utils.io import aoc_runner


def apply_button(x: int, btn: str) -> int:
    inner = btn[1:-1]

    if inner == "oct":
        return int(oct(x)[2:])
    if inner == "bksp":
        return x // 10
    if "->" in inner:
        a, b = inner.split("->")
        s = str(x).replace(a, b)
        return int(s) if s else 0
    if inner.startswith("*"):
        return x * int(inner[1:])
    if inner.startswith("/"):
        return x // int(inner[1:])

    a = int(inner)
    return a if x == 0 else int(f"{x}{a}")


def part1(data: str, **kwargs):
    max_presses = 3
    buttons = data.splitlines()[0].split()

    reached = {0}
    queue = deque([(0, 0)])

    while queue:
        val, presses = queue.popleft()

        if presses == max_presses:
            continue

        for btn in buttons:
            nxt = apply_button(val, btn)
            reached.add(nxt)
            queue.append((nxt, presses + 1))

    return sum(reached)


def part2(data: str, **kwargs):
    buttons = data.splitlines()[0].split()

    reached = {0}
    queue = deque([0])

    while queue:
        val = queue.popleft()

        for btn in buttons:
            nxt = apply_button(val, btn)

            if nxt > 9999:
                continue

            if nxt not in reached:
                reached.add(nxt)
                queue.append(nxt)

    return sum(reached)


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
