from pathlib import Path
from time import perf_counter

DAY = 1

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "inputs" / f"day{DAY:02}.txt"


def parse_input():
    input = {}
    for id in INPUT.read_text().splitlines():
        id_value = str(id)
        if id_value in input:
            input[id_value] += 1
        else:
            input[id_value] = 1

    return input


def part1(data):
    sorted_data = dict(sorted(data.items(), key=lambda x: x[1], reverse=True))

    result = 1
    for key, _ in list(sorted_data.items())[:3]:
        result *= int(key)
        
    return result

        
def part2(data):
    sorted_data = dict(sorted(data.items(), key=lambda x: x[1]))

    result = 1
    for key, _ in list(sorted_data.items())[:3]:
        result *= int(key)
        
    return result


def main():
    start = perf_counter()
    print("Part 1:", part1(parse_input()))
    print("Part 2:", part2(parse_input()))
    print(f"Time: {perf_counter() - start:.6f}s")

if __name__ == "__main__":
    main()
