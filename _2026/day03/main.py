from collections.abc import Iterable
from itertools import pairwise
from functools import reduce
from pathlib import Path

file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    grid = [[c == "#" for c in line.strip()] for line in f.readlines()]


def is_square(x: int, y: int, side: tuple[int, int]) -> bool:
    dx, dy = side
    corners = (
        (x, y),
        (x + dx, y + dy),
        (x + dx - dy, y + dx + dy),
        (x - dy, y + dx),
    )
    return all(
        0 <= y < len(grid) and 0 <= x < len(grid[y]) and grid[y][x] for x, y in corners
    )


def count_squares(x: int, y: int, max_side: int) -> int:
    if max_side < 0:
        return 0
    return sum(is_square(x, y, (side, 0)) for side in range(1, max_side))


def count_squares_with_rot(x: int, y: int, max_side: int) -> int:
    if max_side < 0:
        return 0
    transforms = {(1, 1)}
    count = is_square(x, y, (1, 1))
    for _ in range(max_side):
        transforms = {_ for dx, dy in transforms for _ in ((dx + 1, dy), (dx, dy + 1))}
        count += sum(is_square(x, y, rot) for rot in transforms)
    return count


max_side = len(grid)
p1 = sum(
    count_squares(x, y, min(max_side - y, max_side - x))
    for y, row in enumerate(grid)
    for x, cell in enumerate(row)
    if cell
)
print(p1)

p2 = p1 + sum(
    count_squares_with_rot(x, y, max_side)
    for y, row in enumerate(grid)
    for x, cell in enumerate(row)
    if cell
)
print(p2)
