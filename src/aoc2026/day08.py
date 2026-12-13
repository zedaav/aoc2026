import math
from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/8
"""


class D08Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path):
        # Setup data
        self.seed: str = ""
        self.pw_start = 0
        self.pw_len = 0

        # Go with input file parsing
        super().__init__(input_file)
        self._logger.info(f"pw seed:{self.seed}; pw start:{self.pw_start}; pw len:{self.pw_len}")

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)

        prefix = "Seed: "
        if parsed_line.startswith(prefix):
            self.seed = parsed_line[len(prefix) :]
        else:
            prefix = "Password start: "
            if parsed_line.startswith(prefix):
                self.pw_start = int(parsed_line[len(prefix) :])
            else:
                prefix = "Password length: "
                if parsed_line.startswith(prefix):
                    self.pw_len = int(parsed_line[len(prefix) :])

        return parsed_line

    def get_char(self, pos: int) -> str:
        L0 = len(self.seed)
        while pos > L0:
            d: int = pos - L0
            # Find step n so that n*(n-1)//2 < d <= n*(n+1)//2
            n = math.isqrt(2 * d)
            if n * (n + 1) // 2 < d:
                n += 1

            prev_len = L0 + (n - 1) * n // 2
            j = pos - prev_len - 1
            pos = (2 * n - 1) - j

        return self.seed[pos - 1]


class D08Step1Puzzle(D08Puzzle):
    def solve(self, some_arg: int | str | None = None) -> str:
        return "".join(self.get_char(self.pw_start + i) for i in range(self.pw_len))


class D08Step2Puzzle(D08Puzzle):
    def solve(self, some_arg: int | str | None = None) -> str:
        return "".join(self.get_char(100000000000000 + self.pw_start + i) for i in range(self.pw_len))
