from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/4
"""

# All colors
ALL_COLORS = "roygbv"


class D04Puzzle(AOCPuzzle):
    def _solve(self, lines: list[str]) -> int:
        # Iterate on all lines
        total = 0
        for line in lines:
            # Iterate on all possible lengths
            for length in range(1, len(line) + 1):  # pragma: no branch
                # Grep colors for each position
                length_ok = True
                for pos in range(length):
                    colors = set(line[i] for i in range(pos, len(line), length) if line[i] in ALL_COLORS)
                    if len(colors) > 1:
                        # At least two colors found for this position, so this length is invalid
                        length_ok = False
                        break
                if length_ok:
                    # Found a valid length
                    self._logger.debug(f"Found valid length {length} for line: {line}")
                    total += length
                    break
        return total


class D04Step1Puzzle(D04Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Iterate on all lines
        return self._solve(self.input_lines)


class D04Step2Puzzle(D04Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Work with one single big line
        return self._solve(["".join(self.input_lines)])
