from utils.io import aoc_runner

PART2_OFFSET = 100_000_000_000_000


def parse_input(data: str) -> tuple[str, int, int]:
    """Parse raw puzzle input into seed string, start position, and length.

    Args:
        data: Multi-line input text containing Seed, Password start, and
            Password length entries.

    Returns:
        A tuple ``(seed, start, length)`` where:
            - ``seed`` is the initial string of letters.
            - ``start`` is the 1-based starting index of the target password.
            - ``length`` is the number of characters in the password.
    """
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


def build_step_lengths(seed_len: int, target_len: int) -> list[int]:
    """Compute cumulative string lengths after each extension step up to target_len.

    On step ``s`` (1-based):
    - ``s`` characters starting at 0-based index ``s - 1`` are reversed and
      appended to the end, increasing total length by ``s``.

    Args:
        seed_len: Length of the initial seed string.
        target_len: Minimum required string length to cover the desired slice.

    Returns:
        List of string lengths where ``lengths[0] == seed_len`` and
        ``lengths[s]`` is the string length immediately after step ``s``.
    """
    lengths = [seed_len]
    step = 1

    while lengths[-1] < target_len:
        lengths.append(lengths[-1] + step)
        step += 1

    return lengths


def resolve_char_at(pos: int, seed: str, lengths: list[int]) -> str:
    """Resolve the character at 0-based index ``pos`` by unwinding steps backward.

    At step ``s`` (iterating in reverse from the final step down to 1):
    - Before step ``s``, the string had length ``prev_len = lengths[s - 1]``.
    - Step ``s`` took ``s`` characters starting at 0-based index ``src_start = s - 1``,
      reversed them, and appended them starting at ``prev_len``.
    - If ``pos >= prev_len``, ``pos`` lies inside the appended segment at
      ``offset = pos - prev_len`` (``0 <= offset < s``), so its pre-reversal
      index is ``src_start + (s - 1 - offset)``.

    Args:
        pos: Target 0-based index in the extended string.
        seed: Initial seed string.
        lengths: Cumulative lengths returned by :func:`build_step_lengths`.

    Returns:
        The single character located at ``pos``.
    """
    for s in range(len(lengths) - 1, 0, -1):
        prev_len = lengths[s - 1]
        if pos >= prev_len:
            offset = pos - prev_len
            src_start = s - 1
            pos = src_start + (s - 1 - offset)

    return seed[pos]


def solve_password(seed: str, start: int, length: int) -> str:
    """Extract the password of length ``length`` starting at 1-based ``start``.

    Args:
        seed: Initial seed string.
        start: 1-based starting position of the password.
        length: Number of characters to extract.

    Returns:
        The extracted password string.
    """
    if length <= 0:
        return ""

    start_idx = start - 1
    end_idx = start_idx + length
    target_len = end_idx

    lengths = build_step_lengths(len(seed), target_len)
    chars = [
        resolve_char_at(pos=p, seed=seed, lengths=lengths)
        for p in range(start_idx, end_idx)
    ]
    return "".join(chars)


def part1(data: str, **kwargs) -> str:
    """Solve Part 1 using the original ``Password start`` value."""
    seed, start, length = parse_input(data)
    return solve_password(seed, start, length)


def part2(data: str, **kwargs) -> str:
    """Solve Part 2 after adding ``PART2_OFFSET`` to ``Password start``."""
    seed, start, length = parse_input(data)
    return solve_password(seed, start + PART2_OFFSET, length)


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
