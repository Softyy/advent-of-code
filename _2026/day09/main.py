import math
from enum import Enum, auto
from pathlib import Path


class Dir(Enum):
    N = auto()
    E = auto()
    W = auto()
    S = auto()


board = []


def print_board():
    for row in board:
        print(row)


file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    for line in (_.strip() for _ in f.readlines()):
        board.append(list(line))


def fine_probe(x: int, y: int, d: Dir):
    if not 0 <= y < len(board) and 0 <= x < len(board[0]):
        return False

    match d:
        case Dir.N:
            return y > 0 and board[y - 1][x] in ["|", "F", "7"]
        case Dir.E:
            return (x + 1) < len(board[0]) and board[y][x + 1] in ["-", "7", "J"]
        case Dir.W:
            return x > 0 and board[y][x - 1] in ["-", "F", "L"]
        case Dir.S:
            return (y + 1) < len(board) and board[y + 1][x] in ["|", "L", "J"]


def probe(x: int, y: int, d: Dir):
    if not 0 <= y < len(board) and 0 <= x < len(board[0]):
        return False

    match d:
        case Dir.N:
            return y > 0 and board[y - 1][x] in ["|", "F", "7", "."]
        case Dir.E:
            return (x + 1) < len(board[0]) and board[y][x + 1] in ["-", "7", "J", "."]
        case Dir.W:
            return x > 0 and board[y][x - 1] in ["-", "F", "L", "."]
        case Dir.S:
            return (y + 1) < len(board) and board[y + 1][x] in ["|", "L", "J", "."]


def all_side_probe(x: int, y: int):
    return (
        probe(x, y, Dir.N),
        probe(x, y, Dir.E),
        probe(x, y, Dir.W),
        probe(x, y, Dir.S),
    )


def all_side_fine_probe(x: int, y: int):
    return (
        fine_probe(x, y, Dir.N),
        fine_probe(x, y, Dir.E),
        fine_probe(x, y, Dir.W),
        fine_probe(x, y, Dir.S),
    )


def solve(x: int, y: int):
    # TODO: there's probably a guess of it being not fully determined :S
    probe = all_side_probe(x, y)
    match probe:
        case (1, 1, 0, 0):
            return "L"
        case (1, 0, 1, 0):
            return "J"
        case (1, 0, 0, 1):
            return "|"
        case (0, 1, 1, 0):
            return "-"
        case (0, 1, 0, 1):
            return "F"
        case (0, 0, 1, 1):
            return "7"
        case _:
            ...
    probe = all_side_fine_probe(x, y)
    match probe:
        case (1, 1, 0, 0):
            return "L"
        case (1, 0, 1, 0):
            return "J"
        case (1, 0, 0, 1):
            return "|"
        case (0, 1, 1, 0):
            return "-"
        case (0, 1, 0, 1):
            return "F"
        case (0, 0, 1, 1):
            return "7"
        case _:
            return "."


def fill_via_rules():
    while True:
        new_info = {}

        for y in range(len(board)):
            for x in range(len(board[0])):
                if board[y][x] != ".":
                    continue
                new_char = solve(x, y)
                if new_char == ".":
                    continue
                board[y][x] = new_char
                new_info[(x, y)] = new_char

        if not new_info:
            break


def trace_value(t: str):
    match t:
        case "|":
            return 2
        case "-":
            return 3
        case "F":
            return 5
        case "7":
            return 7
        case "L":
            return 11
        case "J":
            return 13
        case ".":
            return 0
        case "#":
            return 0
        case _:
            raise ValueError(f"no value for {t}")


def calc_print_time():

    total = 0
    for y, row in enumerate(board):
        for x, t in enumerate(row):
            piece = trace_value(t) * (1 + y + 1000 * x)
            total += piece
    return total


fill_via_rules()
print_board()
print(calc_print_time())
