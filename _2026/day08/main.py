import math
from pathlib import Path

file_dir = Path(__file__).resolve().parent
with open(file_dir / "input.txt") as f:
    for num, line in enumerate(f.readlines()):
        match num:
            case 0:
                seed = line[6:].strip()
            case 1:
                pass_start = int(line[16:])
            case 2:
                pass_len = int(line[17:])


def get_letter(idx: int) -> str:
    if idx < len(seed):
        return seed[idx]
    # future step via
    # n**2 -n - 2 * (idx - L)
    dn = idx - len(seed)
    n = (1 + math.isqrt(1 + 8 * dn)) // 2
    k = dn - n * (n - 1) // 2
    return get_letter(2 * n - 2 - k)


print("".join(get_letter(i) for i in range(pass_start - 1, pass_start + pass_len - 1)))
pass_start += 100000000000000
print("".join(get_letter(i) for i in range(pass_start - 1, pass_start + pass_len - 1)))
