from aoc2026.day01 import D01Step1Puzzle, D01Step2Puzzle

from .base import AOCPuzzleTester


class TestD01(AOCPuzzleTester):
    def test_step1_sample(self):
        self.check_solution(D01Step1Puzzle, "d01.sample.txt", 186276)

    def test_step1_input(self):
        self.check_solution(D01Step1Puzzle, "d01.input.txt", 147517440)

    def test_step2_sample(self):
        self.check_solution(D01Step2Puzzle, "d01.sample.txt", 193050)

    def test_step2_input(self):
        self.check_solution(D01Step2Puzzle, "d01.input.txt", 333520242)
