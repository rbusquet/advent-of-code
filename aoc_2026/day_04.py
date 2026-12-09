from pathlib import Path

input = Path(__file__).parent / "input.txt"


def calculate_instructions(barcode: str) -> int:
    for p in range(1, len(barcode) + 1):
        bucket = dict[int, str]()
        for i, char in enumerate(barcode):
            if char == "?":
                continue
            if i % p in bucket:
                if bucket[i % p] != char:
                    break
            else:
                bucket[i % p] = char
        else:
            return p
    return 0


def part_01() -> int:
    total_instructions = 0
    for line in input.read_text().splitlines():
        total_instructions += calculate_instructions(line)
    return total_instructions


def part_02() -> int:
    lines = "".join(input.read_text().splitlines())

    return calculate_instructions(lines)


print(part_01())
print(part_02())
