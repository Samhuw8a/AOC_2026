from __future__ import annotations
from utils.all import *
from utils.modules import *

input_8 = read_input_line("test_08", sep="\n")
input_8 = read_input_line(8, sep="\n")


def part_1(seed: str, start: int, length: int) -> str:
    # print(seed, start, length)
    string = ""
    for i in range(start-1, start+length-1):
        string += get_ith_char(seed, i)
    return string


@lru_cache()
def get_len_and_step_for_char(slen: int, idx: int) -> tuple[int, int]:
    step = 0
    while slen <= idx:
        step += 1
        slen += step
    return slen, step


@lru_cache()
def get_ith_char(seed: str, idx: int) -> str:

    slen, step = get_len_and_step_for_char(len(seed), idx)
    # print(f"get_ith_char: {seed}, {idx}| {slen}:{step}")

    if idx < len(seed):
        return seed[idx]

    offset = slen - idx-1
    # print(f"offset: {offset}")
    return get_ith_char(seed, step+offset-1)

    return ""


def part_2(seed: str, start: int, length: int) -> str:
    return part_1(seed, start+100000000000000, length)


def main() -> int:
    seed: str = input_8[0].split(":")[1].strip()
    start: int = int(input_8[1].split(":")[1])
    length: int = int(input_8[2].split(":")[1])
    # print(part_1("abcde", 5, 6))
    print(f"part1: {part_1(seed, start, length)}")
    print(f"part2: {part_2(seed, start, length)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
