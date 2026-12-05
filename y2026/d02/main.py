from colorama import Fore, Style

from utils.io import aoc_runner


def get_total_distance(raw_program: str) -> int:
    program = raw_program.lower()
    pattern = "roygbv"
    len_pattern = len(pattern)

    total_distance = 0
    curr = 0
    for wp in program:
        target = pattern.index(wp)
        distance = (target - curr + len_pattern) % 6
        curr = target

        if distance == 0:
            distance = 6

        total_distance += distance

    return total_distance


def part1(data: str) -> int:
    programs = data.splitlines()

    total_distances = []

    MAX_LENGTH = 20

    for program in programs:
        total_distance = get_total_distance(program)

        display_program = (
            program[:MAX_LENGTH] + "..." if len(program) > MAX_LENGTH else program
        )

        print(
            f"An robot with program {Fore.LIGHTWHITE_EX}{Style.BRIGHT}{display_program}{Style.RESET_ALL} "
            f"would travel a total distance of "
            f"{Fore.GREEN}{Style.BRIGHT}{total_distance}{Style.RESET_ALL}"
        )
        total_distances.append(total_distance)

    return total_distances[0]


def part2(data: str) -> int:
    # TODO: Implement Part 2
    return len(data) * 2


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
