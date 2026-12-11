from aoc2026.day06 import D06Step1Puzzle, D06Step2Puzzle

from .base import AOCPuzzleTester


class TestD06(AOCPuzzleTester):
    def test_step1_sample(self):
        self.check_solution(D06Step1Puzzle, "d06.sample.txt", 6)

    def test_step1_input(self):
        self.check_solution(D06Step1Puzzle, "d06.input.txt", 1079)

    def test_step2_sample(self):
        self.check_solution(D06Step2Puzzle, "d06.sample.txt", solve_arg="7@1:11,20;2:10,22;3:12,20", expected_solution="12,22")

    def test_step2_input(self):
        self.check_solution(
            D06Step2Puzzle,
            "d06.input.txt",
            "31,40",
            solve_arg="2026@1:47,30;2:29,59;3:56,35",
        )
