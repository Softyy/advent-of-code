from itertools import product
from pathlib import Path

file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    data = f.read().splitlines()

_BLANK = "?"


def find_instruction_size_fast(barcode: str) -> str:
    chars = set(barcode)
    chars.discard(_BLANK)

    if not chars:
        return 1

    def chunk_it(barcode: str, size: int):
        remainder = len(barcode) % size
        padded_barcode = barcode + "?" * (size - remainder)
        return (padded_barcode[n : n + size] for n in range(0, len(barcode), size))

    def match(entry):
        char_set = set(entry)
        char_set.discard(_BLANK)
        return len(char_set) <= 1

    for size in range(len(chars), len(barcode) + 1):
        chunks = list(chunk_it(barcode, size))
        transpose = [_ for _ in zip(*chunks)]

        if all(match(entry) for entry in transpose):
            return size

    raise Exception("Something went wrong")


p1 = sum(find_instruction_size_fast(barcode) for barcode in data)
print(p1)

p2 = find_instruction_size_fast("".join(data))
print(p2)
