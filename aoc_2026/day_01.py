from collections import Counter
from pathlib import Path

input = Path(__file__).parent / "input.txt"


def part_1() -> int:
    a, b, c = Counter(int(i) for i in input.read_text().splitlines()).most_common(3)
    print(a, b, c)
    return a[0] * b[0] * c[0]


def part_2() -> int:
    a, b, c = Counter(int(i) for i in input.read_text().splitlines()).most_common()[-3:]
    print(a, b, c)
    return a[0] * b[0] * c[0]


print(part_1())
print(part_2())
