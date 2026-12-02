from pathlib import Path
from time import perf_counter


def solve(data: list[str]) -> int:
    route = "roygbv"
    current = 0
    steps = 0
    for i in data[0]:
        p = route.find(i)
        if current == p:
            steps += 6
        else:
            if p < current:
                steps+= 6
            steps += p - current
        current = p

    return steps

def solve2(data: list[str]) -> int:
    route2 = "rvbgyo"
    steps = 0
    step = 6
    for i in route2:
        moves_count = data[0].count(i)
        if moves_count > 0:
            if i != "r":
                moves_count -=  1
                steps += step
            step = 5
        else:
            step -= 1
        steps += 6*moves_count
    
    return steps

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