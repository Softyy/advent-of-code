from enum import Enum
import enum
from functools import reduce
from itertools import product
from pathlib import Path
import re

from dataclasses import dataclass
from typing import override


class OpType(Enum):
    APPEND = r"\[(\d+)\]"
    MULT = r"\[\*(\d+)\]"
    DIV = r"\[/(\d+)\]"
    REPLACE = r"\[(\d+)->(\d+)]"
    OCT = r"\[oct\]"
    BKSP = r"\[bksp\]"


@dataclass()
class Op:
    type: OpType
    v1: int | None = None
    v2: int | None = None

    @override
    def __hash__(self) -> int:
        return hash(f"{self.type.name}{self.v1}{self.v2}")


file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    data = f.read().strip().split(" ")

ops: list[Op] = []

for op_str in data:
    for op_type in OpType:
        if m := re.search(op_type.value, op_str):
            match op_type.name:
                case OpType.APPEND.name:
                    val = int(m.group(1))
                    op = Op(OpType.APPEND, val)
                case OpType.MULT.name:
                    val = int(m.group(1))
                    op = Op(OpType.MULT, val)
                case OpType.DIV.name:
                    val = int(m.group(1))
                    op = Op(OpType.DIV, val)
                case OpType.REPLACE.name:
                    v1, v2 = map(int, m.groups())
                    op = Op(OpType.REPLACE, v1, v2)
                case OpType.OCT.name:
                    op = Op(OpType.OCT)
                case OpType.BKSP.name:
                    op = Op(OpType.BKSP)
            ops.append(op)


def process(op: Op, val: int) -> int:
    match op.type:
        case OpType.APPEND:
            assert op.v1 is not None
            if not val:
                return op.v1

            new_val = str(val) + str(op.v1)
            return val if len(new_val) > 4 else int(new_val)
        case OpType.MULT:
            assert op.v1 is not None
            if op.v1 * val > 9999:
                return val
            return op.v1 * val
        case OpType.DIV:
            assert op.v1 is not None
            return val // op.v1
        case OpType.REPLACE:
            assert op.v1 is not None and op.v2 is not None
            new_val = str(val).replace(str(op.v1), str(op.v2))
            if len(new_val) > 4:
                return val
            return int(new_val)
        case OpType.OCT:
            new_val = f"{val:o}"
            if len(new_val) > 4:
                return val
            return int(new_val)
        case OpType.BKSP:
            new_val = str(val)[:-1]
            if not new_val:
                return 0
            return int(new_val)


nums: set[int] = set()


for repeat in range(1, 4):
    for combo in product(ops, repeat=repeat):
        num = reduce(lambda acc, op: process(op, acc), combo, 0)
        nums.add(num)

print(sum(nums))


# start at zero,
NUM_OF_OPS = len(ops)
nodes: dict[int, dict[Op, int]] = {0: {}}

while True:
    try:
        node, info = next(
            (_, data) for _, data in nodes.items() if len(data) < NUM_OF_OPS
        )
    except StopIteration:
        break

    missing_ops = [op for op in ops if op not in info.keys()]

    for op in missing_ops:
        next_node = process(op, node)
        nodes[node].update({op: next_node})
        if not next_node in nodes:
            nodes[next_node] = {}

print(sum(nodes.keys()))
