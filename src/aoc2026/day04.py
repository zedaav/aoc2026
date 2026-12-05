from itertools import product
from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/4
"""

# All colors
ALL_COLORS = "roygbv"


class D04Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Setup data
        self.barcodes: list[list[tuple[int, str]]] = []

        # Go with input file parsing
        super().__init__(input_file)

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)
        barcode: list[tuple[int, str]] = []
        for pos, char in enumerate(parsed_line):
            if char in ALL_COLORS:
                barcode.append((pos, char))
        self.barcodes.append(barcode)

        return parsed_line


class D04Step1Puzzle(D04Puzzle):
    def find_length(self, barcode: list[tuple[int, str]]) -> int:
        # No data in barcode: only wildcards
        if not barcode:
            return 1

        # Iterate on all possible lengths
        for length in range(1, len(barcode) + 1):
            # Iterate on all possible color combinations
            for pattern in product(ALL_COLORS, repeat=length):
                # Check if all positions match
                if all(pattern[exp_i % length] == exp_c for exp_i, exp_c in barcode):
                    self._logger.info(f"Pattern match with {pattern} for barcode {barcode}")
                    return length

        raise RuntimeError(f"No length found for barcode: {barcode}")

    def solve(self, some_arg: int | str | None = None) -> int:
        # Iterate on all lines
        total = 0
        for barcode in self.barcodes:
            total += self.find_length(barcode)
        return total


class D04Step2Puzzle(D04Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        return 0
