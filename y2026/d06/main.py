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


def to_vertices_dict_2_way(data: str):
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

    return vertices


def part1(data: str, **kwargs):
    vertices = to_vertices_dict_2_way(data)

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


TRANSFORMS = [
    lambda x, y: (x, y),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, x),
    lambda x, y: (y, -x),
    lambda x, y: (-y, -x),
]


def local_coords(vertices: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    n = isqrt(len(vertices))
    corners = [v for v, nb in vertices.items() if len(nb) == 2]

    a = corners[0]
    dist_a = bfs_distances(vertices, a)
    b = next(c for c in corners if dist_a[c] == n - 1)
    dist_b = bfs_distances(vertices, b)

    coords = {}
    for node in vertices:
        da, db = dist_a[node], dist_b[node]
        i = (da - db + (n - 1)) // 2
        j = (da + db - (n - 1)) // 2
        coords[node] = (i, j)
    return coords


def part2(data: str, **kwargs):
    vertices = to_vertices_dict_2_way(data)
    mode_option = kwargs.get("mode", "example")
    targets = EXAMPLE_COOR if mode_option == "example" else INPUT_COOR
    target_id = 7 if mode_option == "example" else 2026

    local = local_coords(vertices)

    for f in TRANSFORMS:
        fx, fy = f(*local[1])
        tx, ty = targets[1][0] - fx, targets[1][1] - fy

        ok = True
        for light_id, (X, Y) in targets.items():
            px, py = f(*local[light_id])
            if (px + tx, py + ty) != (X, Y):
                ok = False
                break

        if ok:
            kx, ky = f(*local[target_id])
            return f"{kx + tx},{ky + ty}"

    return ""


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
