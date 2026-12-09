from pathlib import Path

input = Path(__file__).parent / "input.txt"


type Point = tuple[int, int]


def manhattan_distance(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def man_slope(a: Point, b: Point) -> float:
    if a[1] == b[1]:
        return float("inf")
    return abs(a[0] - b[0]) / abs(a[1] - b[1])


def word(grid: list[str], x: Point, s: Point, slope: Point) -> str:
    word = []
    x0, y0 = x
    s0, s1 = s
    while (x0, y0) != (s0, s1):
        word.append(grid[x0][y0])
        x0 += slope[0]
        y0 += slope[1]
    word.append(grid[s0][s1])
    return "".join(word)


def unit_vector(a: Point, b: Point) -> Point | None:
    x1, y1 = a
    x2, y2 = b
    x_diff = x2 - x1
    y_diff = y2 - y1
    if y1 == y2:
        return (x_diff // abs(x_diff), 0)
    if x1 == x2:
        return (0, y_diff // abs(y_diff))
    if abs(x_diff) == abs(y_diff):
        return (x_diff // abs(x_diff), y_diff // abs(y_diff))
    return None


def part_1() -> int:
    x_positions: set[Point] = set()
    s_positions: set[Point] = set()
    grid = input.read_text().splitlines()
    for i, line in enumerate(grid):
        for j, char in enumerate(line):
            if char == "X":
                x_positions.add((i, j))
            if char == "S":
                s_positions.add((i, j))

    count = 0
    for x in x_positions:
        for s in s_positions:
            distance = manhattan_distance(x, s)
            if distance not in (3, 6):
                continue
            slope = unit_vector(x, s)
            if not slope:
                continue
            count += word(grid, x, s, slope) == "XMAS"

    return count


def part_2() -> int:
    a_positions: set[Point] = set()
    grid = input.read_text().splitlines()
    for i, line in enumerate(grid):
        if i == 0 or i == len(grid) - 1:
            continue
        for j, char in enumerate(line):
            if j == 0 or j == len(line) - 1:
                continue
            if char == "A":
                a_positions.add((i, j))

    count = 0
    words = ["MAS", "SAM"]
    for i, j in a_positions:
        leg1 = "".join([grid[i - 1][j - 1], grid[i][j], grid[i + 1][j + 1]])
        leg2 = "".join([grid[i - 1][j + 1], grid[i][j], grid[i + 1][j - 1]])
        count += leg1 in words and leg2 in words

    return count


print(part_1())
print(part_2())
