from __future__ import annotations
from utils.all import *
from utils.modules import Counter, reduce

input_1 = read_input_line("test_01", sep="\n")
input_1 = read_input_line(1, sep="\n")




def part_1(lines: list[int]) -> int:
    c: Counter = Counter(lines)
    comm = c.most_common(3)
    ids = mapl(lambda x: x[0], comm)
    return reduce(lambda x, y: x*y, ids, 1)


def part_2(lines: list[int]) -> int:
    c: Counter = Counter(lines)
    comm = c.most_common()[-3:]
    ids = mapl(lambda x: x[0], comm)
    return reduce(lambda x, y: x*y, ids, 1)


def main() -> int:
    lines = mapl(lambda x: int(x), input_1)
    print(f"part1: {part_1(lines)}")
    print(f"part2: {part_2(lines)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
