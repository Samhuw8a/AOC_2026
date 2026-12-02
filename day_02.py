from __future__ import annotations
from utils.all import *
from utils.modules import Counter

input_2 = read_input_line("test_02", sep="\n")
input_2 = read_input_line(2, sep="\n")


def get_offset(pos: str) -> int:
    match pos:
        case "r":
            offset = 0
        case "o":
            offset = 1
        case "y":
            offset = 2
        case "g":
            offset = 3
        case "b":
            offset = 4
        case "v":
            offset = 5
    return offset


def compare_two_colors(a: str, b: str) -> int:  # in a non racial way
    if a == "r":
        return -1
    return get_offset(b)-get_offset(a)


def get_distance_to(curr: str, nxt: str) -> int:
    if curr == nxt:
        return 6

    curr_off = get_offset(curr)
    nxt_off = get_offset(nxt)
    if curr_off < nxt_off:
        return nxt_off-curr_off
    if curr_off > nxt_off:
        return 6+nxt_off-curr_off
    raise NotImplementedError("how the fuck did we get here")
    return None


def part_1(line: list[str]) -> int:
    tot = 0
    curr = "r"
    for char in line:
        # print(f"from: {curr} to {char}")
        dst = get_distance_to(curr, char)
        # print(dst)
        tot += dst
        curr = char
    return tot


def part_2(line: list[str]) -> int:
    c = Counter(line)
    new_prog: list[str] = []
    for i in "rvbgyo":
        num = c[i]
        for _ in range(num):
            new_prog.append(i)

    return part_1(new_prog)


def main() -> int:
    lines = mapl(lambda x: list(x), input_2)[0]
    print(f"part1: {part_1(lines)}")
    print(f"part2: {part_2(lines)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
