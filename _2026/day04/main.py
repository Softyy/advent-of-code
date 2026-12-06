from pathlib import Path
from typing import assert_never

file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    data = f.read().splitlines()

_BLANK = "?"


def is_one_char_or_blank(entry: str):
    char_set = set(entry)
    char_set.discard(_BLANK)
    return len(char_set) <= 1


def find_instruction_size_fast(barcode: str) -> int:
    def chunk_it(size: int):
        remainder = len(barcode) % size
        padded_barcode = barcode + "?" * (size - remainder)
        return (padded_barcode[n : n + size] for n in range(0, len(barcode), size))

    for size in range(1, len(barcode) + 1):
        chunks = chunk_it(size)
        transpose = zip(*chunks)

        if all(map(is_one_char_or_blank, transpose)):
            return size

    assert_never(barcode)


p1 = sum(find_instruction_size_fast(barcode) for barcode in data)
print(p1)

p2 = find_instruction_size_fast("".join(data))
print(p2)
