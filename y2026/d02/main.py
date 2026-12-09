from collections import Counter

from colorama import Fore, Style

from utils.io import aoc_runner, note

PATTERN = "roygbv"
LEN_PATTERN = len(PATTERN)
MAX_LENGTH_DISPLAY_PROGRAM = 20


def _shorten(text: str, limit: int = MAX_LENGTH_DISPLAY_PROGRAM) -> str:
    return text[:limit] + "..." if len(text) > limit else text


def _hl(text: object, color: str = Fore.LIGHTWHITE_EX) -> str:
    return f"{color}{Style.BRIGHT}{text}{Style.RESET_ALL}"


def part1(data: str, **kwargs) -> int:
    program = data.splitlines()[0].lower()

    total_distance = 0
    curr = 0

    for wp in program:
        target = PATTERN.index(wp)
        distance = (target - curr) % LEN_PATTERN or LEN_PATTERN
        curr = target
        total_distance += distance

    note(f"Program {_hl(_shorten(program))}", icon="🤖")

    return total_distance


def part2(data: str, **kwargs) -> int:
    program = data.splitlines()[0].lower()

    total_distance = 0
    curr = 0
    rearranged = []
    wp_counter = Counter(program)

    while wp_counter:
        best_wp = None
        best_distance = 0

        for wp in wp_counter:
            target = PATTERN.index(wp)
            distance = (target - curr) % LEN_PATTERN or LEN_PATTERN

            if distance > best_distance:
                best_distance = distance
                best_wp = wp

        total_distance += best_distance

        if best_wp is None:
            break

        curr = PATTERN.index(best_wp)
        rearranged.append(best_wp)

        wp_counter[best_wp] -= 1
        if wp_counter[best_wp] == 0:
            del wp_counter[best_wp]

    note(f"Program {_hl(_shorten(program))}", icon="🤖")
    note(
        f"Rearranged {_hl(_shorten(''.join(rearranged)), Fore.CYAN)}",
        icon="🔀",
        when="after",
    )

    return total_distance


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
