from collections import deque
from collections.abc import Callable
from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/5
"""


def octal(a: int) -> int:
    return int(oct(a)[2:])


def bksp(a: int) -> int:
    return int(str(a)[:-1]) if a > 9 else 0


def create_append(offset: int) -> Callable[[int], int]:
    return lambda a: int(str(a) + str(offset))


def create_replace(src: str, dst: str) -> Callable[[int], int]:
    return lambda a: int(str(a).replace(src, dst))


def create_multiply(factor: int) -> Callable[[int], int]:
    return lambda a: a * factor


def create_divide(divisor: int) -> Callable[[int], int]:
    return lambda a: a // divisor


class D05Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Setup data
        self.buttons: list[Callable[[int], int]] = []

        # Go with input file parsing
        super().__init__(input_file)

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)

        for button in parsed_line.split(" "):
            # Check possible instructions
            instruction = button[1:-1]
            if instruction == "oct":
                self.buttons.append(octal)
            elif instruction == "bksp":
                self.buttons.append(bksp)
            elif instruction.isdigit():
                self.buttons.append(create_append(int(instruction)))
            elif instruction[0] == "*":
                self.buttons.append(create_multiply(int(instruction[1:])))
            elif instruction[0] == "/":
                self.buttons.append(create_divide(int(instruction[1:])))
            elif "->" in instruction:
                src, dst = tuple(instruction.split("->", 2))
                self.buttons.append(create_replace(src, dst))
            else:  # pragma: no cover
                self._logger.warning(f"Unknown instruction: {instruction}")

        return parsed_line


class D05Step1Puzzle(D05Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        results = set([0])
        currents = set([0])
        for _ in range(3):
            nexts: set[int] = set()
            for current in currents:
                for button in self.buttons:
                    nexts.add(button(current))
            currents = nexts
            results.update(currents)
        return sum(results)


class D05Step2Puzzle(D05Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        results = set([0])
        candidates = deque([0])
        while candidates:
            current = candidates.popleft()
            for button in self.buttons:
                next_value = button(current)
                if (next_value < 10_000) and (next_value not in results):
                    results.add(next_value)
                    candidates.append(next_value)
        return sum(results)
