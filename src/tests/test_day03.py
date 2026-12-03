from aoc2026.day03 import D03Step1Puzzle, D03Step2Puzzle

from .base import AOCPuzzleTester


class TestD03(AOCPuzzleTester):
    def test_step1_sample(self):
        self.check_solution(D03Step1Puzzle, "d03.sample1.txt", 1)
        self.check_solution(D03Step1Puzzle, "d03.sample2.txt", 2)
        self.check_solution(D03Step1Puzzle, "d03.sample5.txt", 5)
        self.check_solution(D03Step1Puzzle, "d03.sample30.txt", 30)

    def test_step1_input(self):
        self.check_solution(D03Step1Puzzle, "d03.input.txt", 334)

    def test_step2_sample(self):
        self.check_solution(D03Step2Puzzle, "d03.2.sample1.txt", 1)
        self.check_solution(D03Step2Puzzle, "d03.2.sample2.txt", 1)
        self.check_solution(D03Step2Puzzle, "d03.2.sample3.txt", 1)
        self.check_solution(D03Step2Puzzle, "d03.2.sample4.txt", 1)
        self.check_solution(D03Step2Puzzle, "d03.2.sample5.txt", 6)
        self.check_solution(D03Step2Puzzle, "d03.2.sample6.txt", 6)
        self.check_solution(D03Step2Puzzle, "d03.2.sample7.txt", 5)
        self.check_solution(D03Step2Puzzle, "d03.2.sample8.txt", 196)

    def test_step2_input(self):
        self.check_solution(D03Step2Puzzle, "d03.input.txt", 1620)
