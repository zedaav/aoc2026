import re
from math import sqrt
from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/6
"""


class D06Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Setup data
        self.nodes: dict[str, set[str]] = {}

        # Go with input file parsing
        super().__init__(input_file)

        # Reckon grid side length
        self.side_len = int(sqrt(len(self.nodes)))

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)

        def connect(a: str, b: str):
            if a not in self.nodes:
                self.nodes[a] = set()
            self.nodes[a].add(b)

        # Split key and connections
        key, connections = tuple(parsed_line.split("-", maxsplit=2))
        for other in connections.split(","):
            connect(key, other)
            connect(other, key)

        return parsed_line

    def _add_to_grid(self, grid: list[list[str]], y: int, x: int, value: str, seen: dict[str, tuple[int, int]]):
        grid[y][x] = value
        seen[value] = (x, y)

    def _follow_side(self, grid: list[list[str]], side: int, seen: dict[str, tuple[int, int]]) -> None:
        for offset in range(1, self.side_len):
            if side == 0:
                point = grid[0][offset]
                previous = grid[0][offset - 1]
            else:
                point = grid[offset][0]
                previous = grid[offset - 1][0]

            for candidate_point in self.nodes[point]:
                if candidate_point == previous:
                    # Don't come back
                    continue
                if len(self.nodes[candidate_point]) == 4:
                    # Ignore inner point
                    continue
                if len(self.nodes[candidate_point]) <= 3:  # pragma: no branch
                    # Next point on the side
                    if side == 0:
                        self._add_to_grid(grid, 0, offset + 1, candidate_point, seen)
                    else:
                        self._add_to_grid(grid, offset + 1, 0, candidate_point, seen)
                    break
            else:  # pragma: no cover
                raise RuntimeError(f"Didn't found next side {side} point")

            # Found the other corner?
            if len(self.nodes[candidate_point]) == 2:
                # Yes, got it
                break
        else:  # pragma: no cover
            raise RuntimeError(f"Didn't found next {side} corner")

    def build_grid(self) -> tuple[list[list[str]], dict[str, tuple[int, int]]]:
        # Build grid
        grid: list[list[str]] = [[""] * self.side_len for _ in range(self.side_len)]
        seen: dict[str, tuple[int, int]] = {}

        # Find any corner
        for corner, others in self.nodes.items():
            if len(others) == 2:
                # Got one!
                self._logger.info(f"Found a corner at {corner}; others: {others}")
                break
        else:  # pragma: no cover
            raise RuntimeError("Didn't found any corner")
        others_list = list(others)
        self._add_to_grid(grid, 0, 0, corner, seen)
        self._add_to_grid(grid, 0, 1, others_list[0], seen)
        self._add_to_grid(grid, 1, 0, others_list[1], seen)

        # Follow 0 side until next corner
        self._follow_side(grid, 0, seen)
        self._logger.info(f"Line 1 is: {grid[0]}")

        # Follow 1 side until next corner
        self._follow_side(grid, 1, seen)
        self._logger.info(f"First column is: {[grid[x][0] for x in range(self.side_len)]}")

        # Build all remaining lines
        for y in range(1, self.side_len):
            for x in range(1, self.side_len):
                # Check for intersection between previous top and left nodes
                candidates = self.nodes[grid[y - 1][x]].intersection(self.nodes[grid[y][x - 1]]) - seen.keys()
                assert len(candidates) == 1, f"Not only 1 intersection between {self.nodes[grid[y - 1][x]]} and {self.nodes[grid[y][x - 1]]}"
                self._add_to_grid(grid, y, x, candidates.pop(), seen)
            self._logger.info(f"Line {y + 1} is: {grid[y]}")

        return grid, seen


class D06Step1Puzzle(D06Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        return int(self.build_grid()[0][self.side_len // 2][self.side_len // 2])


Position = tuple[int, int]
Positions = tuple[Position, Position, Position]
Factors = tuple[int, int, int, int, int, int]


class D06Step2Puzzle(D06Puzzle):
    def resolve_factors(self, virtual_pos: Positions, real_pos: Positions) -> Factors:
        (u1, v1), (u2, v2), (u3, v3) = virtual_pos
        (x1, y1), (x2, y2), (x3, y3) = real_pos
        D = u1 * (v2 - v3) + u2 * (v3 - v1) + u3 * (v1 - v2)
        a = (x1 * (v2 - v3) + x2 * (v3 - v1) + x3 * (v1 - v2)) // D
        b = (u1 * (x2 - x3) + u2 * (x3 - x1) + u3 * (x1 - x2)) // D
        c = (x1 * (u2 * v3 - u3 * v2) + x2 * (u3 * v1 - u1 * v3) + x3 * (u1 * v2 - u2 * v1)) // D
        d = (y1 * (v2 - v3) + y2 * (v3 - v1) + y3 * (v1 - v2)) // D
        e = (u1 * (y2 - y3) + u2 * (y3 - y1) + u3 * (y1 - y2)) // D
        f = (y1 * (u2 * v3 - u3 * v2) + y2 * (u3 * v1 - u1 * v3) + y3 * (u1 * v2 - u2 * v1)) // D
        return (a, b, c, d, e, f)

    def solve(self, requirement: str) -> str:  # type: ignore
        # Build grid
        _, coordinates = self.build_grid()

        # Parse requirement: target@1:x,y;2:x,y;3:x,y
        m = re.match(r"(.*)@1:(\d+),(\d+);2:(\d+),(\d+);3:(\d+),(\d+)", requirement)
        assert m is not None
        target = m.group(1)

        # Reckon factors
        u1, v1, u2, v2, u3, v3 = tuple(int(m.group(x)) for x in range(2, 8))
        a, b, c, d, e, f = self.resolve_factors(
            (coordinates["1"], coordinates["2"], coordinates["3"]),
            ((u1, v1), (u2, v2), (u3, v3)),
        )

        # Reckon position accordingly
        xv, yv = coordinates[target]
        x = a * xv + b * yv + c
        y = d * xv + e * yv + f

        return f"{x},{y}"
