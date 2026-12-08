from pathlib import Path
from time import perf_counter

DAY = 2

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "inputs" / f"day{DAY:02}.txt"


def parse_input():
    return list(INPUT.read_text())
    

def part1(data):
    pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    current = "r"

    total = 0
    for color in data:
        move = ((pos[color] - pos[current] - 1) % 6) + 1
        total += move
        current = color
    return total
        

def part2(data):
    pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    current = "r"
    
    total = 0
    while len(data) > 0:
        unique = set(data)
        letter, best_move = "r", -1
        
        for color in data: 
            move = ((pos[color] - pos[current] - 1) % 6) + 1
            if move > best_move:
                letter, best_move = color, move
                
        total += best_move
        current = letter
        data.remove(letter)
        
    return total


def main():
    start = perf_counter()
    print("Part 1:", part1(parse_input()))
    print("Part 2:", part2(parse_input()))
    print(f"Time: {perf_counter() - start:.6f}s")

if __name__ == "__main__":
    main()
