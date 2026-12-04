from itertools import product
from pathlib import Path

file_dir = Path(__file__).resolve().parent
with open(file_dir / "example.txt") as f:
    data = f.read().splitlines()

_BLANK = "?"


def valid_match(barcode: str, new_barcode: str) -> bool:
    return all(a == _BLANK or a == b for (a, b) in zip(barcode, new_barcode))


def find_instruction(barcode: str) -> str:
    chars = set(barcode)
    chars.discard(_BLANK)

    if not chars:
        # can be any char
        return "*"

    def possible_instructions(repeat: int):
        return (_ for _ in product(chars, repeat=repeat) if len(set(_)) == len(chars))

    for repeat in range(len(chars), len(barcode) + 1):
        for i in possible_instructions(repeat):
            instruction = "".join(i)

            filled = (instruction * ((len(barcode) // len(i)) + 1))[: len(barcode)]

            if valid_match(barcode, filled):
                return instruction

    raise Exception("Something went wrong")


p1 = sum(len(find_instruction(barcode)) for barcode in data)
print(p1)

p2 = len(find_instruction("".join(data)))
print(p1)
