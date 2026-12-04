from __future__ import annotations
from utils.all import *
from utils.modules import *

input_4 = read_input_line("test_04", sep="\n")
input_4 = read_input_line(4, sep="\n")


def fits(a: str, b: str) -> tuple[str, bool]:
    wind = list(a)
    tested = list(b)
    if len(a) != len(b):
        raise NotImplementedError(
            "How did we get here")

    for i in range(len(a)):
        if (wind[i] != "?" and tested[i] != "?" and wind[i] != tested[i]):
            return a, False
        elif wind[i] == "?":
            wind[i] = tested[i]
    return "".join(wind), True


def fits_all(window: str, s: str) -> bool:
    size = len(window)
    remainder = len(s) % size
    if remainder:
        s += "?" * (size - remainder)

    for i in range(len(s) // size):
        window, fit = fits(window, s[i * size: (i + 1) * size])
        if not fit:
            return False
    return True


def get_min_instruction(code: str) -> int:

    number_of_non_joker = len(set(code.replace("?", "")))

    if number_of_non_joker in (0, 1):
        return 1

    for window_width in range(number_of_non_joker, len(code)+1):
        # print(code, window_width, fits_all(code[:window_width], code[window_width:]))

        # check if the first "window_width" charackters fit into all of the other pairs of charackters else go to the next width

        if fits_all(code[:window_width], code[window_width:]):
            # print(code[:window_width], "|", code[window_width:], "fits")
            return window_width

    raise NotImplementedError(
        "How did we get here")
    return 1


def part_1(codes: list[str]) -> int:
    # codes = mapl(lambda x: x.replace("?", "J"), codes)
    # print(codes)
    instruction_len = mapl(get_min_instruction, codes)
    # print(instruction_len)
    return sum(instruction_len)


def part_2(codes: list[str]) -> int:
    barcode = "".join(codes)
    return part_1([barcode])


def main() -> int:
    codes = mapl(str, input_4)
    # print(get_min_instruction("vg?????gg"))
    # print("-"*10)
    # print(get_min_instruction("??bg?v??"))
    print(f"part1: {part_1(codes)}")
    print(f"part2: {part_2(codes)}")
    return 0


"""

vg?????gg
vggvggvgg

"""

if __name__ == "__main__":
    raise SystemExit(main())
