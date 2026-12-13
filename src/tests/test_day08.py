from aoc2026.day08 import D08Step1Puzzle, D08Step2Puzzle

from .base import AOCPuzzleTester


class TestD08(AOCPuzzleTester):
    def test_step1_sample(self):
        self.check_solution(D08Step1Puzzle, "d08.sample.txt", "dceacbed")

    def test_step1_input(self):
        self.check_solution(D08Step1Puzzle, "d08.input.txt", "dthdmkthbqmktvth")

    def test_step2_sample(self):
        self.check_solution(D08Step2Puzzle, "d08.sample.txt", "edebcaac")

    def test_step2_input(self):
        self.check_solution(D08Step2Puzzle, "d08.input.txt", "qtktvdbqmkhtvdbq")
