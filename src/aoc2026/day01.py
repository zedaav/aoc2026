from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/1
"""


class D01Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Keep map of ids + count
        self.cids: dict[int, int] = {}

        # Go with input file parsing
        super().__init__(input_file)

        # Dump parsed ids
        self._logger.info(f"Parsed IDs: {self.cids}")

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)

        # Feed map
        if line:  # pragma: no branch
            cid = int(line)
            if cid in self.cids:
                self.cids[cid] += 1
            else:
                self.cids[cid] = 1

        return parsed_line

    def _solve(self, reverse: bool) -> int:
        # Get 3 most/least common IDs
        ret = 1
        for cid, _ in sorted(self.cids.items(), key=lambda _t: _t[1], reverse=reverse)[:3]:
            ret *= cid
        return ret


class D01Step1Puzzle(D01Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Multiply 3 top most ids
        return self._solve(True)


class D01Step2Puzzle(D01Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        return self._solve(False)
