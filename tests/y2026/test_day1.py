from y2026.day1 import solution
from pathlib import Path

def test_part1_example_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day1" / "example.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 186276

def test_part2_example_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day1" / "example.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 193050

def test_part1_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day1" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 76923790

def test_part2_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day1" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 117046800