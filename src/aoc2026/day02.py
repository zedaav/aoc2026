from pathlib import Path

from .puzzle import AOCPuzzle

"""
Template for puzzle solution implementation
Solutions for https://adventofcode.com/2026/day/2
"""

PATTERN = "roygbv"
"""Waypoints pattern"""

DUAL_PATTERN = PATTERN * 2
"""Double pattern for distances calculation"""

DISTANCES = {PATTERN[offset]: {DUAL_PATTERN[offset + offset2]: offset2 for offset2 in range(1, len(PATTERN) + 1)} for offset in range(len(PATTERN))}
"""
Distances maps for pattern

First key level: current position
Second key level: next position
Value: distance between current and next position
"""


class D02Puzzle(AOCPuzzle):
    def __init__(self, input_file: Path | None = None, input_text: str | None = None):
        # Setup data
        self.program: str = ""

        # Go with input file parsing
        super().__init__(input_file, input_text)

        # Dump input data
        self._logger.info(f">>> program: {self.program}")
        self._logger.info(f">>> distances: {DISTANCES}")

    def parse_line(self, index: int, line: str) -> str:
        # Super call to get line
        parsed_line = super().parse_line(index, line)
        if parsed_line:  # pragma: no branch
            self.program = parsed_line
        return parsed_line


class D02Step1Puzzle(D02Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Iterate on program and sum distances
        current_position = "r"
        total_distance = 0
        for next_position in self.program:
            total_distance += DISTANCES[current_position][next_position]
            current_position = next_position
        return total_distance


class D02Step2Puzzle(D02Puzzle):
    def solve(self, some_arg: int | str | None = None) -> int:
        # Count and order all letters in program
        program_letters: dict[str, int] = {}
        for letter in self.program:
            if letter not in program_letters:
                program_letters[letter] = 0
            program_letters[letter] += 1
        self._logger.info(f">>> program letters: {program_letters}")

        # Start for "r"
        next_position = "r"
        processed_letters: set[str] = set()
        total_distance = 0

        # Iterate until all letters are processed in program
        while len(processed_letters) < len(PATTERN):  # pragma: no branch
            # Count all letters in program that are not processed yet for the next position
            processed_letters.add(next_position)
            offset_distance = (program_letters[next_position] - (1 if len(processed_letters) > 1 else 0)) * 6
            total_distance += offset_distance
            self._logger.info(f"processing color {next_position}: count={program_letters[next_position]}, offset={offset_distance}, new={total_distance}")

            # Determine next position to process
            candidates: set[str] = set()
            max_distance = 0
            best_candidate = ""
            for letter in self.program:
                if letter not in processed_letters | candidates:
                    # Maximize distance for next letter
                    offset_distance = DISTANCES[next_position][letter]
                    if offset_distance > max_distance:
                        max_distance = offset_distance
                        best_candidate = letter
                    candidates.add(letter)

                    # All letters processed?
                    if len(processed_letters | candidates) == len(PATTERN):
                        break

            # Switch to next letter to process, if any
            if max_distance == 0 or best_candidate == "":
                break
            total_distance += max_distance
            self._logger.info(f"moving to color {best_candidate}: offset={max_distance}, new={total_distance}")
            next_position = best_candidate

        return total_distance
