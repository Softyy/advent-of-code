from pathlib import Path
from dataclasses import dataclass, field
from typing import override


@dataclass
class Light:
    id: int
    connections: set[Light] = field(default_factory=set)

    @override
    def __hash__(self):
        return self.id

    @override
    def __repr__(self):
        return f"[{self.id}]->{','.join(str(c.id) for c in self.connections)}"


lights: dict[int, Light] = {}

grid: dict[tuple(int, int), int] = {}

input_lights_pos: {
    (47, 30): 1,
    (29, 59): 2,
    (56, 35): 3,
}

example_lights_pos: {
    (11, 20): 1,
    (10, 22): 2,
    (12, 22): 3,
}


def connect(id1: int, id2: int):
    l1 = lights.setdefault(id1, Light(id1))
    l2 = lights.setdefault(id2, Light(id2))
    l1.connections.add(l2)
    l2.connections.add(l1)


file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    for line in f.readlines():
        src, dests = line.split("-")
        src_id = int(src)
        dest_ids = map(int, dests.split(","))

        for dest_id in dest_ids:
            connect(src_id, dest_id)


def find_dist(light: Light) -> int:
    path: dict[int, int] = {light.id: 0}

    def dp(l: Light, dist: int):
        new_dist = dist + 1
        for c in l.connections:
            prev_dist = path.get(c.id)
            if prev_dist is None:
                path[c.id] = new_dist
            else:
                if prev_dist <= new_dist:
                    continue
                path[c.id] = new_dist
            dp(c, new_dist)

    dp(light, 0)
    return max(path.values())


def place_grid():
    light1 = lights.get(1)
    light2 = lights.get(2)
    light3 = lights.get(3)

    # connect 1 to 2


grid = example_lights_pos


# lights_dists = [(_id, find_dist(l)) for _id, l in lights.items()]
# p1 = min(lights_dists, key=lambda d: d[1])
# print(p1[0])

place_grid()


print(grid.get())
