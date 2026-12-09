import re
from collections import deque
from dataclasses import dataclass
from pathlib import Path

input = Path(__file__).parent / "input.txt"

BUTTON_PATTERN = re.compile(
    r"\[(?:(?P<append>\d+)|\*(?P<multiply>\d+)|/(?P<divide>\d+)|"
    r"(?P<old>\d+)->(?P<new>\d+)|(?P<oct>oct)|(?P<backspace>bksp))\]"
)


@dataclass
class Display:
    value: str = "0"

    def append(self, char: str) -> None:
        if self.value == "0":
            self.value = char
        else:
            self.value += char

    def multiply(self, factor: int) -> None:
        self.value = str(int(self.value) * factor)

    def divide(self, factor: int) -> None:
        self.value = str(int(self.value) // factor)

    def replace(self, old: str, new: str) -> None:
        self.value = self.value.replace(old, new)

    def oct(self) -> None:
        value = str(int(self.value, 10))  # Convert to decimal first
        self.value = oct(int(value))[2:]  # Convert to octal and remove '0o' prefix

    def backspace(self) -> None:
        self.value = self.value[:-1] if len(self.value) > 1 else "0"

    def press(self, button: str, max_digits: int | None = None) -> None:
        match = BUTTON_PATTERN.fullmatch(button)
        if match is None:
            raise ValueError(f"Unknown button: {button}")

        previous_value = self.value
        groups = match.groupdict()
        match groups:
            case {"append": str() as char}:
                self.append(char)
            case {"multiply": str() as factor}:
                self.multiply(int(factor))
            case {"divide": str() as factor}:
                self.divide(int(factor))
            case {"old": str() as old, "new": str() as new}:
                self.replace(old, new)
            case {"oct": "oct"}:
                self.oct()
            case _:
                self.backspace()

        if max_digits is not None and len(self.value) > max_digits:
            self.value = previous_value


def part_01() -> int:
    buttons = input.read_text().split(" ")
    from itertools import product

    results = set[int]()
    for presses in range(1, 4):
        for button_sequence in product(buttons, repeat=presses):
            display = Display()
            for button in button_sequence:
                display.press(button)
            results.add(int(display.value))

    return sum(results)


def part_02() -> int:
    buttons = input.read_text().split(" ")

    to_visit = deque(["0"])
    visited = set[str]()
    while to_visit:
        current_value = to_visit.popleft()
        if current_value in visited:
            continue
        visited.add(current_value)

        for button in buttons:
            display = Display(current_value)
            display.press(button, max_digits=4)
            if display.value not in visited:
                to_visit.append(display.value)
    return sum(int(value) for value in visited)


print(part_01())
print(part_02())
