from pathlib import Path

from pytest_multilog import TestHelper

from aoc2026.puzzle import AOCPuzzle


# Base class for AOC puzzles tests
class AOCPuzzleTester(TestHelper):
    INPUTS_ROOT = Path(__file__).parent / "inputs"

    # Access to input file
    def get_input(self, name: str) -> Path:
        return self.INPUTS_ROOT / name

    # Test puzzle solution
    def check_solution(self, puzzle: type[AOCPuzzle], input_name: str | None, expected_solution: int | str, solve_arg: int | str | None = None):
        # Solve puzzle
        p: AOCPuzzle
        if input_name:
            p = puzzle(input_file=self.get_input(input_name))
        elif isinstance(solve_arg, str):
            p = puzzle(input_text=solve_arg)
        else:
            raise ValueError("Either input_name or solve_arg must be provided")
        solution = p.solve() if solve_arg is None else p.solve(solve_arg)

        # Verify solution
        assert solution == expected_solution, f"Solution not found (expected: {expected_solution} / found: {solution})"
