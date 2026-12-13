from aoc2026.day07 import D07Step1Puzzle, D07Step2Puzzle
from aoc2026.day07_other import solve

from .base import AOCPuzzleTester


class TestD07(AOCPuzzleTester):
    def test_step1_sample(self):
        self.check_solution(D07Step1Puzzle, "d07.sample.txt", "10185,13797")
        assert solve(self.get_input("d07.sample.txt"), "SHOVEL") == "10185,13797"

    def test_step1_input(self):
        self.check_solution(D07Step1Puzzle, "d07.input.txt", "12663,19080")
        assert solve(self.get_input("d07.input.txt"), "SHOVEL") == "12663,19080"

    def test_step2_input(self):
        # self.check_solution(D07Step2Puzzle, "d07.input.txt", "")
        assert solve(self.get_input("d07.input.txt"), "X") == ""
