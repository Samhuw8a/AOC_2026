from __future__ import annotations
from utils.all import *
from utils.modules import *
from itertools import product
from typing import Callable, Any

input_5 = read_input_line("test_05", sep="\n")
input_5 = read_input_line(5, sep="\n")

FUNCTIONS = Callable[[Any, Any, Any], Any]


def converter(inp: str) -> Any:
    res = []
    for inst in inp.split():
        inst = inst.strip("[]")
        if inst.startswith("*"):
            res.append(lambda x, n=int(inst[-1]): x * n)  # type: ignore

        elif inst.startswith("/"):
            res.append(lambda x, n=int(inst[-1]): x//n)  # type: ignore

        elif inst == "oct":
            res.append(lambda x: int(format(x, "o")))  # type: ignore

        elif "->" in inst:
            res.append(lambda x, a=inst[0],  # type:ignore
                       b=inst[-1]: int(str(x).replace(a, b)))  # type:ignore

        elif inst == "bksp":
            res.append(lambda x: int("0"+str(x)[:-1]))  # type: ignore

        else:
            res.append(lambda x, n=inst: int(str(x)+n))  # type: ignore
    return res


def part_1(instr: list[FUNCTIONS]) -> int:
    reachable = []
    for i in instr:
        reachable.append(i(0))  # type:ignore

    for i, j in product(instr, repeat=2):
        reachable.append(j(i(0)))  # type:ignore

    for i, j, k in product(instr, repeat=3):
        reachable.append(k(j(i(0))))  # type:ignore

    # print(sorted(list(set(reachable))))
    return sum(list(set(reachable)))


def part_2(instr: list[FUNCTIONS]) -> int:
    return 0


def main() -> int:
    instr = mapl(converter, input_5)[0]
    # print(instr[4](173))
    print(f"part1: {part_1(instr)}")
    print(f"part2: {part_2(instr)}")
    return 0


"""

vg?????gg
vggvggvgg

"""

if __name__ == "__main__":
    raise SystemExit(main())
