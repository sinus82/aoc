from y2026.day5 import solution
from pathlib import Path

def test_part1_example_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day5" / "example.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 4268

def test_part2_example_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day5" / "example.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 35332647

def test_part1_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day5" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 24395

def test_part2_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day5" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 41656435