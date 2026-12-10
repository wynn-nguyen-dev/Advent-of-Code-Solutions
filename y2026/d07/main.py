import re

from utils.io import aoc_runner

AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
OFF = re.compile(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)")
MID = re.compile(r"(\w+) is between (\w+) and (\w+)")

EPS = 1e-9
Row = dict[str, float]
Pivots = dict[str, tuple[Row, float, float]]  # v + sum(c*u) = (rx, ry)


def clean(row: Row) -> None:
    for u in [u for u, c in row.items() if abs(c) < EPS]:
        del row[u]


def add(piv: Pivots, row: Row, rx: float, ry: float) -> None:
    """Add one equation, keeping every pivot row fully reduced."""
    # Substitute the pivots we already know.
    for v in [v for v in row if v in piv]:
        k = row.pop(v)
        prow, px, py = piv[v]
        for u, c in prow.items():
            row[u] = row.get(u, 0) - k * c
        rx -= k * px
        ry -= k * py
    clean(row)

    if not row:
        if abs(rx) > EPS or abs(ry) > EPS:
            raise ValueError("Conflicting constraints")
        return

    # New pivot: normalize, then substitute it into the older pivot rows.
    pv = next(iter(row))
    k = row.pop(pv)
    row = {u: c / k for u, c in row.items()}
    rx, ry = rx / k, ry / k
    for w, (prow, qx, qy) in piv.items():
        if pv in prow:
            c = prow.pop(pv)
            for u, cc in row.items():
                prow[u] = prow.get(u, 0) - c * cc
            clean(prow)
            piv[w] = (prow, qx - c * rx, qy - c * ry)
    piv[pv] = (row, rx, ry)


def parse(text: str) -> Pivots:
    piv: Pivots = {}
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if m := AT.fullmatch(line):
            add(piv, {m[1]: 1.0}, int(m[2]), int(m[3]))
        elif m := OFF.fullmatch(line):
            row: Row = {m[1]: 1.0}
            row[m[4]] = row.get(m[4], 0) - 1.0
            add(piv, row, int(m[2]), int(m[3]))
        elif m := MID.fullmatch(line):
            row = {}
            for n, k in ((m[1], 2.0), (m[2], -1.0), (m[3], -1.0)):
                row[n] = row.get(n, 0) + k
            add(piv, row, 0, 0)
        else:
            raise ValueError(f"Cannot parse line: {line!r}")
    return piv


def find(data: str, target: str) -> str:
    piv = parse(data)
    # Determined only if it is a pivot with no free variable left in its row.
    if target not in piv or piv[target][0]:
        raise ValueError(f"Cannot determine location of {target!r}")
    _, x, y = piv[target]
    return f"{round(x)},{round(y)}"


def part1(data: str, **kwargs) -> str:
    return find(data, "SHOVEL")


def part2(data: str, **kwargs) -> str:
    return find(data, "X")


@aoc_runner(submit_p1=False, submit_p2=False)
def main() -> None:
    pass


if __name__ == "__main__":
    main()
