from y2026.day2 import solution
from pathlib import Path

def test_part1_example_input():
    assert solution.solve(["obbvb"]) == 16

def test_part1_example_input1():
    assert solution.solve(["roygbv"]) == 11

def test_part1_example_input2():
    assert solution.solve(["vbgyor"]) == 30

def test_part1_example_input3():
    assert solution.solve(["vvvvvv"]) == 35

def test_part2_example_input():
    assert solution.solve2(["roygbvroygbvroygbv"]) == 103

def test_part2_example_input1():
    assert solution.solve2(["vrvbvg"]) == 33

def test_part2_example_input2():
    assert solution.solve2(["groovyyoyo"]) == 55

def test_part2_example_input3():
    assert solution.solve2(["o"]) == 1

def test_part2_example_input4():
    assert solution.solve2(["ov"]) == 7

def test_part2_example_input5():
    assert solution.solve2(["obbv"]) == 19

def test_part1_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day2" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve(data) == 3690

def test_part2_real_input():
    input_path = Path(__file__).parents[2] / "y2026" / "day2" / "input.txt"
    data = input_path.read_text(encoding="utf-8").splitlines()

    assert solution.solve2(data) == 6115