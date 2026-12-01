import math
from pathlib import Path
from collections import Counter

current_dir = Path(__file__).resolve().parent
with open(current_dir / "input.txt") as f:
    data = map(int, f.read().splitlines())

c = Counter(data)

p1 = math.prod(list(zip(*c.most_common(3)))[0])
print(p1)

p2 = math.prod(list(zip(*c.most_common()[::-1][:3]))[0])
print(p2)
