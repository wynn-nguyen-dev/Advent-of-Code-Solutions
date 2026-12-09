from utils.io import aoc_runner

TREE_SYMBOL = "#"


def _to_coordinator_set_and_dict(data: str):
    tree_map = data.splitlines()

    tree_set: set[tuple[int, int]] = set()
    tree_by_col: dict[int, list[int]] = {}

    for x, row in enumerate(tree_map):
        for y, pos in enumerate(row):
            if pos == TREE_SYMBOL:
                tree_set.add((x, y))

                tree_by_col.setdefault(x, []).append(y)

    return tree_set, tree_by_col


def part1(data: str, **kwargs):
    (tree_set, tree_by_col) = _to_coordinator_set_and_dict(data)

    total_squares = 0

    for x, ys in tree_by_col.items():
        total_trees = len(ys)

        for i in range(total_trees - 1):
            for j in range(i + 1, total_trees):
                y1 = ys[i]
                y2 = ys[j]

                d = y2 - y1

                # print(f"({x}, {y1}), ({x}, {y2}), ({x + d}, {y1}), ({x + d}, {y2})")

                if (x + d, y1) in tree_set and (x + d, y2) in tree_set:
                    total_squares += 1

    return total_squares


def part2(data: str, **kwargs):
    (tree_set, _) = _to_coordinator_set_and_dict(data)

    total_squares = 0
    trees = list(tree_set)
    n = len(trees)

    for i in range(n):
        r1, c1 = trees[i]

        for j in range(n):
            if i == j:
                continue

            r2, c2 = trees[j]

            dr = r2 - r1
            dc = c2 - c1

            p3 = (r2 - dc, c2 + dr)
            p4 = (r1 - dc, c1 + dr)

            if p3 in tree_set and p4 in tree_set:
                total_squares += 1

    return total_squares // 4


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
