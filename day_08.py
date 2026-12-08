from __future__ import annotations
from utils.all import *
from utils.modules import *

input_8 = read_input_line("test_08", sep="\n")
# input_8 = read_input_line(8, sep="\n")


def part_1(seed: str, start: int, length: int) -> str:
    print(seed, start, length)
    string = seed
    idx: int = 0
    while len(string) < start+length:
        string += string[idx:(2*idx)+1][::-1]
        idx += 1
    return string[start-1:start+length-1]


def part_2(seed: str, start: int, length: int) -> str:
    return part_1(seed, start+100000000000000, length)


def main() -> int:
    seed: str = input_8[0].split(":")[1].strip()
    start: int = int(input_8[1].split(":")[1])
    length: int = int(input_8[2].split(":")[1])
    print(f"part1: {part_1(seed, start, length)}")
    print(f"part2: {part_2(seed, start, length)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
