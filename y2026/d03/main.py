from utils.io import aoc_runner

TREE_SYMBOL = "#"


def part1(data: str):
    tree_map = data.splitlines()

    tree_set = set()
    tree_by_col = {}

    for x, row in enumerate(tree_map):
        for y, pos in enumerate(row):
            if pos == TREE_SYMBOL:
                tree_set.add((x, y))

                tree_by_col.setdefault(x, []).append(y)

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


def part2(data: str):
    pass


@aoc_runner(submit_p1=False, submit_p2=False)
def main():
    pass


if __name__ == "__main__":
    main()
