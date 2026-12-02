import sys
from dataclasses import dataclass
from itertools import pairwise, starmap
from functools import reduce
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


@dataclass
class Dist:
    loops: int = 0
    idx: int = 0


def calc_travel_dist(colours: str) -> int:
    def next(start: Dist, edge: tuple[str, str]) -> Dist:
        v1, v2 = map(colour_val, edge)
        d = (v2 - v1 - 1) % 6 + 1
        total_idx = start.idx + d
        return Dist(start.loops + total_idx // 6, total_idx % 6)

    dist = reduce(next, pairwise(colours), Dist())
    return dist.loops * 6 + dist.idx


p1 = calc_travel_dist("r" + data)
print(p1)

p2 = calc_travel_dist(sorted(list("r" + data), key=colour_val, reverse=True))
print(p2)
