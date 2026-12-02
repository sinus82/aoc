from pathlib import Path
from time import perf_counter
from itertools import groupby

def calculate(data: list[str], reverse: bool) -> int:
    a = list(map(int, data))
    d = dict()
    for i in a:
        d[i] = d.setdefault(i,0)+1
    s = 1
    for i in sorted(d, key = d.get, reverse=reverse)[:3]:
        s *= i

    return s

def solve(data: list[str]) -> int:
    return calculate(data, True)

def solve2(data: list[str]) -> int:
    return calculate(data, False)

if __name__ == "__main__":
    data = Path("input.txt").read_text(encoding="utf-8").splitlines()
    start = perf_counter()
    print(solve(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")
    start = perf_counter()
    print(solve2(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")