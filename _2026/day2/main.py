import sys
from pathlib import Path

file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    data = f.read().strip()


def colour_val(colour: str) -> int:
    match colour:
        case "r":
            return 6  # let's work modulo 6
        case "o":
            return 1
        case "y":
            return 2
        case "g":
            return 3
        case "b":
            return 4
        case "v":
            return 5
        case _:
            raise ValueError("Not roygbv")


def calc_travel_dist(colours: str) -> int:
    loops = 0
    idx = 0
    next_idx = sys.maxsize

    for colour in colours:
        next_idx = colour_val(colour) % 6
        if next_idx <= idx:
            loops += 1
        idx = next_idx

    return loops * 6 + idx


p1 = calc_travel_dist(data)
print(p1)

p2 = calc_travel_dist(sorted(list(data), key=colour_val, reverse=True))
print(p2)
