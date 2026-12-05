from pathlib import Path
from time import perf_counter
from itertools import product

def calculate(buttons: tuple[str, str, str]) -> int:
    s = 0
    for i in buttons:
        if i[0] == "/":
            a = s//int(i[1:])
        elif i[0] == "b":
            a = s//10
        elif i[0] == "*":
            a = int(s*int(i[1:]))
        elif i[0] == "o":
            a = int(oct(s)[2:])
        elif len(i) > 2 and i[2] == ">":
            a = int(str(s).replace(i[0], i[3]))
        else:
            a = s*10+int(i)

        if a < 10000:
            s = a

    return s

def solve(data: list[str]) -> int:
    button = [b.strip("[]") for b in data[0].split()]
    unique_values = dict()
    sum = 0
    for i in product(button, repeat=3):
        s = calculate(i)
        if unique_values.setdefault(s, 0) == 0:
            unique_values[s] = 1
            sum += s

    return sum

def apply_button(button: str, s: int) -> tuple[int, bool]:
    if button[0] == "/":
        a = s // int(button[1:])
    elif button[0] == "b":
        a = s // 10
    elif button[0] == "*":
        a = s * int(button[1:])
    elif button[0] == "o":
        a = int(oct(s)[2:])
    elif len(button) > 2 and button[2] == ">":
        a = int(str(s).replace(button[0], button[3]))
    else:
        a = s * 10 + int(button)

    if a < 10000:
        return a, False
    return s, True

def solve2(data: list[str]) -> int:
    buttons = [b.strip("[]") for b in data[0].split()]

    current_states = {(0, False)}
    i = 0
    while True:
        next_states = set()
        for s, stopped in current_states:
            if stopped:
                next_states.add((s, True))
            else:
                for btn in buttons:
                    next_states.add(apply_button(btn, s))
        i += 1
        if len(next_states) == len(current_states):
            break
        current_states = next_states
    
    print(f"Stopped after {i} iterations")
    unique_values = {s for s, _ in current_states}
    return sum(unique_values)

if __name__ == "__main__":
    data = Path("example.txt").read_text(encoding="utf-8").splitlines()
    start = perf_counter()
    print(solve(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")
    start = perf_counter()
    print(solve2(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")