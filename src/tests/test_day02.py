from aoc2026.day02 import D02Step1Puzzle, D02Step2Puzzle

from .base import AOCPuzzleTester


class TestD02(AOCPuzzleTester):
    def test_step1_sample(self):
        self.check_solution(D02Step1Puzzle, "d02.sample.txt", 16)

    def test_step1_input(self):
        self.check_solution(D02Step1Puzzle, "d02.input.txt", 3341)

    def test_step2_sample(self):
        self.check_solution(D02Step2Puzzle, None, 32, "rybryb")
        self.check_solution(D02Step2Puzzle, None, 33, "vrvbvg")
        self.check_solution(D02Step2Puzzle, None, 55, "groovyyoyo")
        self.check_solution(D02Step2Puzzle, None, 103, "roygbvroygbvroygbv")

    def test_step2_input(self):
        self.check_solution(D02Step2Puzzle, "d02.input.txt", 5497)
