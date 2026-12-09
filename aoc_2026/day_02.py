from collections import Counter
from itertools import cycle
from pathlib import Path

input = Path(__file__).parent / "input.txt"


def part_01() -> int:
    wayfinds = enumerate(cycle("roygbv"))
    program = input.read_text().strip()
    distance = 0

    for color in program:
        for i, wayfind in wayfinds:
            if color == wayfind:
                distance = max(distance, i)
                break
    return distance


def part_02() -> int:
    colors = "roygbv"
    program = input.read_text().strip()
    instructions = Counter(program)
    position = 0
    distance = 0

    while instructions.total():
        options = list[tuple[int, int, str]]()

        for color in colors:
            if instructions[color] == 0:
                continue

            target = colors.index(color)
            moves = (target - position) % len(colors)
            if moves == 0:  # loop around the other way
                moves = len(colors)
            options.append((moves, target, color))

        moves, position, color = max(options)
        distance += moves
        instructions[color] -= 1

    return distance


print(part_01())
print(part_02())
