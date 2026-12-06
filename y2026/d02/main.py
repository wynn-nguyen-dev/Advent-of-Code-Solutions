from colorama import Fore, Style

from utils.io import aoc_runner

PATTERN = "roygbv"
LEN_PATTERN = len(PATTERN)

MAX_LENGTH_DISPLAY_PROGRAM = 20


def get_total_distance(raw_program: str) -> int:
    program = raw_program.lower()

    total_distance = 0
    curr = 0

    for wp in program:
        target = PATTERN.index(wp)
        distance = (target - curr + LEN_PATTERN) % LEN_PATTERN or LEN_PATTERN

        curr = target

        total_distance += distance

    return total_distance


def part1(data: str) -> list[int]:
    programs = data.splitlines()

    total_distances: list[int] = []

    for program in programs:
        total_distance = get_total_distance(program)

        display_program = (
            program[:MAX_LENGTH_DISPLAY_PROGRAM] + "..."
            if len(program) > MAX_LENGTH_DISPLAY_PROGRAM
            else program
        )

        print(
            f"A robot with program "
            f"{Fore.LIGHTWHITE_EX}{Style.BRIGHT}{display_program}{Style.RESET_ALL} "
            f"would travel a total distance of "
            f"{Fore.GREEN}{Style.BRIGHT}{total_distance}{Style.RESET_ALL}"
        )

        total_distances.append(total_distance)

    return total_distances


def get_rearranged_and_new_total_distance(raw_program: str) -> tuple[str, int]:
    program = raw_program.lower()

    total_distance = 0
    curr = 0
    rearranged = []

    from collections import Counter

    wp_counter = Counter(program)

    while wp_counter:
        best_wp = None
        best_distance = 0

        for wp, count in wp_counter.items():
            if count == 0:
                continue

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

    return "".join(rearranged), total_distance


def part2(data: str) -> list[int]:
    programs = data.splitlines()

    total_distances: list[int] = []

    for program in programs:
        rearranged, total_distance = get_rearranged_and_new_total_distance(program)

        display_program = (
            program[:MAX_LENGTH_DISPLAY_PROGRAM] + "..."
            if len(program) > MAX_LENGTH_DISPLAY_PROGRAM
            else program
        )

        display_rearranged = (
            rearranged[:MAX_LENGTH_DISPLAY_PROGRAM] + "..."
            if len(rearranged) > MAX_LENGTH_DISPLAY_PROGRAM
            else rearranged
        )

        print(
            f"A robot with program "
            f"{Fore.LIGHTWHITE_EX}{Style.BRIGHT}{display_program}{Style.RESET_ALL} "
            f"could be rearranged into "
            f"{Fore.CYAN}{Style.BRIGHT}{display_rearranged}{Style.RESET_ALL}, "
            f"giving a total distance of "
            f"{Fore.GREEN}{Style.BRIGHT}{total_distance}{Style.RESET_ALL}"
        )

        total_distances.append(total_distance)

    return total_distances


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
