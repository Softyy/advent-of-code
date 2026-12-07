from pathlib import Path
from typing import assert_never, override
from dataclasses import dataclass

data = {}


@dataclass
class Pos:
    x: int
    y: int

    @override
    def __repr__(self):
        return f"{self.x},{self.y}"

    @override
    def __add__(self, other):
        return Pos(self.x + other.x, self.y + other.y)


@dataclass
class Location:
    name: str
    pos: Pos

    @override
    def __repr__(self):
        return repr(self.pos)


@dataclass
class RelativeLocation:
    name: str
    ref: str
    delta: Pos

    @override
    def __repr__(self):
        return f"{ref}+({self.delta})"


@dataclass
class Middle:
    name: str
    p1: str
    p2: str

    @override
    def __repr__(self):
        return f"{p1}<->{p2}"


file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    for line in f.readlines():
        name, info = line.strip().split(" is ")

        if info.startswith("at"):
            x, y = info[3:].split(",")
            data[name] = Location(name, Pos(int(x), int(y)))
        elif info.startswith("between"):
            p1, p2 = info[8:].split(" and ")
            data[name] = Middle(name, p1, p2)
        else:
            coords, ref = info.split(" from ")
            x, y = coords.split(",")
            data[name] = RelativeLocation(name, ref, Pos(int(x), int(y)))


def get_or_update(name):
    ref = data.get(name)

    if not isinstance(ref, Location):
        pos = solve(ref.name)
        data[ref.name] = Location(ref.name, pos)
    else:
        pos = ref.pos
    return pos


def solve(name: str):

    item = data.get(name)
    if isinstance(item, Location):
        return item.pos
    elif isinstance(item, RelativeLocation):
        pos = get_or_update(item.ref)
        new_pos = pos + item.delta
        data[name] = Location(name, new_pos)
        return new_pos
    else:
        p1 = get_or_update(item.p1)
        p2 = get_or_update(item.p2)
        new_pos = Pos((p1.x + p2.x) // 2, (p1.y + p2.y) // 2)
        data[name] = Location(name, new_pos)
        return new_pos


print(solve("SHOVEL"))
