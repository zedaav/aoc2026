import logging
import re
from dataclasses import dataclass
from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/7
"""


@dataclass
class Location:
    name: str
    x: int | None
    y: int | None

    def resolve(self, resolution_path: list[str]):
        if self.name in resolution_path:
            raise ValueError(f"Cyclic resolution detected ({self.name} already in {resolution_path})")
        resolution_path.append(self.name)


@dataclass
class StaticLocation(Location):
    pass


@dataclass
class RelativeLocation(Location):
    all_locs: dict[str, list[Location]]
    other: str

    def resolve_other_loc(self, other: str, resolution_path: list[str]) -> Location:
        if other not in self.all_locs:
            raise IndexError(f"Unknown location {other}")

        # Iterate on known constraints, to find one which match
        for other_loc in self.all_locs[other]:
            try:
                other_loc.resolve(list(resolution_path))
                assert (other_loc.x is not None) and (other_loc.y is not None), f"Unresolved loc: {other_loc}"
                return other_loc
            except ValueError as e:
                logging.warning(f"Ignore loc resolution from {self.name}: {e}")
        else:
            raise ValueError(f"Failed to resolve other loc {other} from {self.name}: everything failed")


@dataclass
class OffsetLocation(RelativeLocation):
    dx: int
    dy: int

    def resolve(self, resolution_path: list[str]):
        super().resolve(resolution_path)
        if self.x is None and self.y is None:
            other_loc = self.resolve_other_loc(self.other, resolution_path)
            assert (other_loc.x is not None) and (other_loc.y is not None)
            self.x = other_loc.x + self.dx
            self.y = other_loc.y + self.dy


@dataclass
class BetweenLocation(RelativeLocation):
    yet_another: str

    def resolve(self, resolution_path: list[str]):
        super().resolve(resolution_path)
        if self.x is None and self.y is None:
            other_loc = self.resolve_other_loc(self.other, resolution_path)
            yet_another_loc = self.resolve_other_loc(self.yet_another, resolution_path)
            assert (other_loc.x is not None) and (other_loc.y is not None)
            assert (yet_another_loc.x is not None) and (yet_another_loc.y is not None)
            self.x = (other_loc.x + yet_another_loc.x) // 2
            self.y = (other_loc.y + yet_another_loc.y) // 2


@dataclass
class MirrorLocation(RelativeLocation):
    center: str

    def resolve(self, resolution_path: list[str]):
        super().resolve(resolution_path)
        if self.x is None and self.y is None:
            other_loc = self.resolve_other_loc(self.other, resolution_path)
            center_loc = self.resolve_other_loc(self.center, resolution_path)
            assert (other_loc.x is not None) and (other_loc.y is not None)
            assert (center_loc.x is not None) and (center_loc.y is not None)
            dx = center_loc.x - other_loc.x
            dy = center_loc.y - other_loc.y
            self.x = center_loc.x + dx
            self.y = center_loc.y + dy


class D07Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Setup data
        self.all_locations: dict[str, list[Location]] = {}

        # Go with input file parsing
        super().__init__(input_file)

    def _add_loc(self, loc_name: str, loc: Location):
        if loc_name not in self.all_locations:
            self.all_locations[loc_name] = []
        self.all_locations[loc_name].append(loc)

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)

        # Try known patterns
        m = re.match(r"([A-Z]+) is at (\d+),(\d+)", line)
        if m:
            a = m.group(1)
            self._add_loc(a, StaticLocation(name=a, x=int(m.group(2)), y=int(m.group(3))))
        else:
            m = re.match(r"([A-Z]+) is ([\+\-\d]+),([\+\-\d]+) from ([A-Z]+)", line)
            if m:
                a, dx, dy, b = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
                self._add_loc(a, OffsetLocation(name=a, x=None, y=None, other=b, dx=dx, dy=dy, all_locs=self.all_locations))
                self._add_loc(b, OffsetLocation(name=b, x=None, y=None, other=a, dx=dx, dy=dy, all_locs=self.all_locations))
            else:
                m = re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line)
                if m:
                    A, B, C = m.group(1), m.group(2), m.group(3)
                    # A is between B, and C
                    self._add_loc(A, BetweenLocation(name=A, x=None, y=None, other=B, yet_another=C, all_locs=self.all_locations))
                    # B is mirror of C through A
                    self._add_loc(B, MirrorLocation(name=B, x=None, y=None, other=C, center=A, all_locs=self.all_locations))
                    # C is mirror of B through A
                    self._add_loc(C, MirrorLocation(name=C, x=None, y=None, other=B, center=A, all_locs=self.all_locations))
                else:  # pragma: no cover
                    raise AssertionError(f"Don't know how to parse: {line}")

        return parsed_line


class D07Step1Puzzle(D07Puzzle):
    def solve(self, some_arg: int | str | None = None) -> str:
        # Recursively resolve SHOVEL location
        shovel_loc = self.all_locations["SHOVEL"][0]
        shovel_loc.resolve([])
        return f"{shovel_loc.x},{shovel_loc.y}"


class D07Step2Puzzle(D07Puzzle):
    def solve(self, some_arg: int | str | None = None) -> str:
        # Recursively resolve X location
        shovel_loc = self.all_locations["X"][0]
        shovel_loc.resolve([])
        return f"{shovel_loc.x},{shovel_loc.y}"
