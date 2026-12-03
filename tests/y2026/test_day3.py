from y2026.day3 import solution
from pathlib import Path

def test_part1_example_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 1
    assert solution.solve1(data) == 1

def test_part1_example1_1_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_1.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 1
    assert solution.solve1(data) == 1

def test_part1_example1_2_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_2.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 2
    assert solution.solve1(data) == 2

def test_part1_example1_3_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_3.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 2
    assert solution.solve1(data) == 2

def test_part1_example1_4_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_4.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 5
    assert solution.solve1(data) == 5

def test_part1_example1_5_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_5.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 30
    assert solution.solve1(data) == 30

def test_part1_example1_6_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_6.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 3185
    assert solution.solve1(data) == 3185

def test_part2_example2_1_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example2_1.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 1

def test_part2_example2_2_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example2_2.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 6

def test_part2_example2_3_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example2_3.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 5

def test_part2_example2_4_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example2_4.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 196

def test_part2_example1_6_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "example1_6.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 15015

def test_part1_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 294
    assert solution.solve1(data) == 294

def test_part2_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day3" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 1317