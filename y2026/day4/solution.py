from pathlib import Path
from time import perf_counter

def solve(data: list[str]) -> int:
    s = 0
    for row in data:
        for i in range(1,len(row)+1):
            reg_exp = list(row[:i])
            reg_exp_index = 0
            for c in row:
                if c == "?" or c == reg_exp[reg_exp_index%i] or reg_exp[reg_exp_index%i] == "?":
                    if reg_exp[reg_exp_index%i] == "?":
                        reg_exp[reg_exp_index%i] = c
                else:
                    break
                reg_exp_index += 1
            
            if reg_exp_index == len(row):
                s += i
                break
    
    return s

def s3(data: list[str]) -> int:
    s = 0
    for row in data:
        for i in range(1, len(row) + 1):
            if all(len(set(row[j::i]) - {"?"}) <= 1 for j in range(i)):
                s += i
                break
    return s

def s3a(data: list[str]) -> int:
  s = 0
  for row in data:
    print(f"=== Badam słowo: '{row}' ===")
    for i in range(1, len(row) + 1):
      print(f"\nSprawdzam długość wzorca i = {i}:")
      pasuje = True

      for j in range(i):
        fragment = row[j::i]
        zbior = set(fragment) - {"?"}
        print(f"  pozycja j={j} -> fragment: '{fragment}' -> set: {zbior}")

        if len(zbior) > 1:
          pasuje = False

      if pasuje:
        print(f"-> SUKCES! Najkrótszy wzorzec ma długość {i}\n")
        s += i
        break
  return s    

def solve2(data: list[str]) -> int:
    return s3(["".join(data)])

if __name__ == "__main__":
    data = Path("input.txt").read_text(encoding="utf-8").splitlines()
    # start = perf_counter()
    # print(s3(data))
    # end = perf_counter()
    # print(f"Execution time: {(end - start) * 1000:.6f} ms")
    start = perf_counter()
    print(solve2(data))
    end = perf_counter()
    print(f"Execution time: {(end - start) * 1000:.6f} ms")