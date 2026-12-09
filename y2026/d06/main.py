from collections import deque
from math import isqrt

from utils.io import aoc_runner


def bfs_distances(vertices: dict[int, set[int]], start: int) -> dict[int, int]:
    queue: deque[int] = deque([start])
    dist: dict[int, int] = {start: 0}

    while queue:
        curr = queue.popleft()

        for nxt in vertices.get(curr, ()):
            if nxt not in dist:
                dist[nxt] = dist[curr] + 1
                queue.append(nxt)

    return dist


def part1(data: str, **kwargs):

    vertices: dict[int, set[int]] = {}

    for raw_line in data.strip().splitlines():
        line = raw_line.strip()
        if not line:
            continue

        key, values = line.split("-", 1)
        u = int(key)
        vertices.setdefault(u, set())

        for v_str in values.split(","):
            v = int(v_str)
            vertices.setdefault(v, set())
            vertices[u].add(v)
            vertices[v].add(u)

    total_nodes = len(vertices)
    grid_size = isqrt(total_nodes)
    target_dist = grid_size - 1

    corners = [node for node, neighbors in vertices.items() if len(neighbors) == 2]
    if not corners:
        return

    candidates: set[int] | None = None
    for corner in corners:
        dist = bfs_distances(vertices, corner)
        at_target = {node for node, d in dist.items() if d == target_dist}
        candidates = at_target if candidates is None else candidates & at_target

    if not candidates:
        return

    return next(iter(candidates))


EXAMPLE_COOR = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
INPUT_COOR = {1: (47, 30), 2: (29, 59), 3: (56, 35)}


def part2(data: str, **kwargs):
    pass


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
