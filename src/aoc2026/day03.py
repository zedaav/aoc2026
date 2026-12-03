from itertools import combinations
from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/3
"""


class D03Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Setup data
        self.all_trees: set[tuple[int, int]] = set()
        self.trees_per_line: dict[int, list[int]] = {}
        self.forest_size: int = 0

        # Go with input file parsing
        super().__init__(input_file)

        # Ensure forest size (must be a square)
        assert self.forest_size == len(self.input_lines)

        self._logger.info(f"Found {len(self.all_trees)} trees")

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)

        # Ensure forest size is consistent
        if not self.forest_size:
            self.forest_size = len(parsed_line)
        else:
            assert self.forest_size == len(parsed_line)

        # Enumerate on chars to find trees
        y = index - 1
        for x, char in enumerate(parsed_line):
            if char == "#":
                self.all_trees.add((x, y))
                if y not in self.trees_per_line:
                    self.trees_per_line[y] = []
                self.trees_per_line[y].append(x)

        return parsed_line


class D03Step1Puzzle(D03Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Iterate on trees per lines
        squares_count = 0
        for y, trees in self.trees_per_line.items():
            for offset, x1 in enumerate(trees[:-1]):
                for x2 in trees[offset + 1 :]:
                    # Check if bottom corners are also trees
                    square_size = x2 - x1
                    if all((cx, cy) in self.all_trees for cx, cy in [(x1, y + square_size), (x2, y + square_size)]):
                        squares_count += 1

        return squares_count


class D03Step2Puzzle(D03Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Iterate on all trees couples
        squares_count = 0
        found_squares: set[frozenset[tuple[int, int]]] = set()
        for (x1, y1), (x2, y2) in combinations(self.all_trees, 2):
            # Get offsets + Check if bottom corners are also trees
            dx, dy = x2 - x1, y2 - y1
            x3, y3 = x2 - dy, y2 + dx
            x4, y4 = x3 - dx, y3 - dy
            if all((cx, cy) in self.all_trees for cx, cy in [(x3, y3), (x4, y4)]):
                square = frozenset({(x1, y1), (x2, y2), (x3, y3), (x4, y4)})
                if square not in found_squares:
                    self._logger.debug(f"Found square: {square}")
                    found_squares.add(square)
                    squares_count += 1
        return squares_count
