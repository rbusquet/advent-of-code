from collections.abc import Iterator
from itertools import combinations
from pathlib import Path

input = Path(__file__).parent / "input.txt"


def iter_trees() -> Iterator[tuple[int, int]]:
    tree_map = input.read_text().splitlines()

    for row, trees in enumerate(tree_map):
        for col, tree in enumerate(trees):
            if tree == "#":
                yield col, row


def part_01() -> int:
    all_trees = sorted(iter_trees())
    count = 0
    for pair in combinations(all_trees, 2):
        (r1, c1), (r2, c2) = sorted(pair)
        if r1 == r2 or c1 == c2:
            continue

        if r2 - r1 == c2 - c1:
            corners = [
                (r1, c1),
                (r1, c2),
                (r2, c1),
                (r2, c2),
            ]
            if all(corner in all_trees for corner in corners):
                count += 1

    return count


def part_02() -> int:
    all_trees = sorted(iter_trees())
    tree_set = set(all_trees)
    squares = set[frozenset[tuple[int, int]]]()
    for pair in combinations(all_trees, 2):
        (r1, c1), (r2, c2) = sorted(pair)
        vector = (c2 - c1, r2 - r1)
        perp_vector = (-vector[1], vector[0])
        corners = frozenset(
            [
                (r1, c1),
                (r2, c2),
                (r1 + perp_vector[1], c1 + perp_vector[0]),
                (r2 + perp_vector[1], c2 + perp_vector[0]),
            ]
        )
        if corners <= tree_set:
            squares.add(corners)
    return len(squares)


print(part_01())
print(part_02())
