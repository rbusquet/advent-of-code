import enum
from collections import defaultdict, deque
from math import isqrt
from operator import itemgetter
from pathlib import Path

from more_itertools import first

input = Path(__file__).parent / "input.txt"


def bfs(node: int, graph: dict[int, list[int]]) -> dict[int, int]:
    to_visit = deque([node])
    distances = dict[int, int]({node: 0})
    while to_visit:
        current_value = to_visit.popleft()

        for neighbor in graph[current_value]:
            if neighbor not in distances:
                distances[neighbor] = distances[current_value] + 1
                to_visit.append(neighbor)
    return distances


def part_01() -> int:
    contents = input.read_text()

    graph = defaultdict[int, list[int]](list)
    for line in contents.splitlines():
        a, links = line.split("-")
        for b in links.split(","):
            graph[int(a)].append(int(b))
            graph[int(b)].append(int(a))

    eccentricities = dict[int, int]()
    for node in graph:
        eccentricities[node] = max(bfs(node, graph).values())

    return min(eccentricities.items(), key=itemgetter(1))[0]


class Rotation(enum.Flag):
    SWAP = enum.auto()
    FLIP_X = enum.auto()
    FLIP_Y = enum.auto()


def orient(point: tuple[int, int], rotation: Rotation, length: int) -> tuple[int, int]:
    x, y = point
    if rotation & Rotation.SWAP:
        x, y = y, x
    if rotation & Rotation.FLIP_X:
        x = length - x
    if rotation & Rotation.FLIP_Y:
        y = length - y
    return x, y


def place(
    point: tuple[int, int],
    rotation: Rotation,
    length: int,
    offset: tuple[int, int],
) -> tuple[int, int]:
    x, y = orient(point, rotation, length)
    return x + offset[0], y + offset[1]


def part_02() -> tuple[int, int]:
    contents = input.read_text()

    graph = defaultdict[int, list[int]](list)
    for line in contents.splitlines():
        a, links = line.split("-")
        for b in links.split(","):
            graph[int(a)].append(int(b))
            graph[int(b)].append(int(a))
    area = len(graph)  # every square in the grid is a node
    side = isqrt(area)
    if side * side != area:
        raise ValueError("Not a square")
    L = side - 1

    corner_a, *corners = [
        node for node, neighbors in graph.items() if len(neighbors) == 2
    ]
    corner_a_distances = bfs(corner_a, graph)
    diagonal = first(n for n in corners if corner_a_distances[n] == L * 2)
    corners.remove(diagonal)
    corner_b, corner_c = corners

    print(corner_a, corner_b, corner_c, diagonal)
    corner_b_distances = bfs(corner_b, graph)
    corner_c_distances = bfs(corner_c, graph)
    coordinates = {}
    coordinates[corner_a] = (0, 0)
    coordinates[corner_c] = (L, 0)
    coordinates[corner_b] = (0, L)

    for v in graph:
        x = (corner_a_distances[v] - corner_c_distances[v] + L) // 2
        y = (corner_a_distances[v] - corner_b_distances[v] + L) // 2
        coordinates[v] = (x, y)

    for bits in range(1 << len(Rotation)):
        rotation = Rotation(bits)

        x1, y1 = orient(coordinates[1], rotation, L)
        offset = (47 - x1, 30 - y1)

        if place(coordinates[2], rotation, L, offset) == (29, 59) and place(
            coordinates[3], rotation, L, offset
        ) == (56, 35):
            return place(coordinates[2026], rotation, L, offset)

    raise ValueError("impossible grid")


print(part_01())
print(part_02())
