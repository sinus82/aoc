from pathlib import Path
from time import perf_counter
from itertools import combinations

def solve(data: list[str]) -> int:
    xl = []
    s = 0
    y = 0
    for sy in data:
        x_pos = [i for i, x in enumerate(sy) if x == '#']
        par = list(combinations(x_pos, 2))
        for p in par:
            dx = p[1]-p[0]
            if (y-dx,p) in xl:
                s+= 1
            xl.append((y,p))
        y+=1
    return s

def solve1(data: list[str]) -> int:
    s = 0
    y = 0
    for sy in data:
        x_pos = [i for i, x in enumerate(sy) if x == '#']
        for x in x_pos:
            n_x_pos = [i for i, x1 in enumerate(sy) if i > x and x1 == '#']
            for x1 in n_x_pos:
                dx = x1-x
                if( y-dx >=0 and data[y-dx][x] == '#' and data[y-dx][x1] == '#'):
                    s += 1
        y+=1
    return s

def solve2(data: list[str]) -> int:
    s = 0
    y = 0
    x_len = len(data[0])
    for sy in data:
        x_pos = [i for i, x in enumerate(sy) if x == '#']
        for x in x_pos:
             for y1 in range(0, y):
                n_x_pos = [i for i, x1 in enumerate(data[y1]) if x1 == '#' and i > x]
                for x1 in n_x_pos:
                    dx = x1-x
                    dy = y-y1
                    if (x-dy >=0 and y-dx >= 0 and data[y-dx][x-dy] == '#' and
                        x-dy+dx < x_len and y-dx-dy >=0 and data[y-dx-dy][x-dy+dx] == '#'):
                        s += 1
        y += 1
    return s+solve(data)

if __name__ == "__main__":
    data = Path("example1_6.txt").read_text(encoding="utf-8").splitlines()
    start = perf_counter()
    print(solve(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")
    tart = perf_counter()
    print(solve1(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")
    start = perf_counter()
    print(solve2(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")