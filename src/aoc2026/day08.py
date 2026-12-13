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


class D08Step1Puzzle(D08Puzzle):
    def solve(self, some_arg: int | str | None = None) -> str:
        # Brute force resolution
        step = 0
        pw = self.seed
        while len(pw) < (self.pw_start + self.pw_len):
            step += 1
            pw += pw[step - 1 : (2 * step) - 1][::-1]
            self._logger.info(f"step {step}: {pw}")
        return pw[self.pw_start - 1 : self.pw_start - 1 + self.pw_len]


class D08Step2Puzzle(D08Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        return 0
