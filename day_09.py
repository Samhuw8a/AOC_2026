from __future__ import annotations
from utils.all import *
from utils.modules import *

input_9 = read_input_line("test_09", sep="\n")
input_9 = read_input_line(9, sep="\n")

UPPER: set = {"7", "F"}
LOWER: set = {"J", "L"}

LEFT: set = {"F", "L"}
RIGHT: set = {"7", "J"}

COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def print_graph(G: defaultdict, n: int, m: int) -> None:
    for i in range(n):
        for j in range(m):
            print(G[(i, j)], end="")
        print()


def part_1(G: defaultdict, n: int, m: int) -> int:
    # print_graph(G, n, m)
    print("="*30)
    changed = True
    while changed:
        # print("-"*30)
        # print_graph(G, n, m)
        changed = False
        for i in range(n):
            if changed:
                break
            for j in range(n):
                if changed:
                    break

                if G[(i, j)] != ".":
                    continue

                """
                    1:       2:       3:       4:
                    ##       ##       #X -> L  X# -> J
                    #X -> F  X# -> 7  ##       ##
                """
                # Case 1
                if G[(i-1, j)] == G[(i-1, j-1)] == G[(i, j-1)] == "#":
                    G[(i, j)] = "F"
                    changed = True
                # Case 2
                elif G[(i-1, j)] == G[(i-1, j+1)] == G[(i, j+1)] == "#":
                    G[(i, j)] = "7"
                    changed = True
                # Case 3
                elif G[(i+1, j)] == G[(i+1, j-1)] == G[(i, j-1)] == "#":
                    G[(i, j)] = "L"
                    changed = True
                # Case 4
                elif G[(i-1, j)] == G[(i-1, j+1)] == G[(i, j+1)] == "#":
                    G[(i, j)] = "J"
                    changed = True
                # get all nescecary connections from each direction
                def left() -> bool: return G[(i, j-1)] in LEFT.union({"-"})
                def nleft() -> bool: return G[(i, j-1)] in RIGHT.union({"#", "|"})

                def right() -> bool: return G[(i, j+1)] in RIGHT.union({"-"})
                def nright() -> bool: return G[(i, j+1)] in LEFT.union({"#", "|"})

                def top() -> bool: return G[(i-1, j)] in UPPER.union({"|"})
                def ntop() -> bool: return G[(i-1, j)] in LOWER.union({"#", "-"})

                def bottom() -> bool: return G[(i+1, j)] in LOWER.union({"|"})
                def nbottom() -> bool: return G[(i+1, j)] in UPPER.union({"#", "-"})

                if bottom() and top():
                    G[(i, j)] = "|"
                    changed = True

                if nright() and nleft():
                    G[(i, j)] = "|"
                    changed = True

                if left() and right():
                    G[(i, j)] = "-"
                    changed = True
                if ntop() and nbottom():
                    G[(i, j)] = "-"
                    changed = True

                # F charackter if bottom and right or !left and !top and (bottom or left)
                if (bottom() and right()):
                    G[(i, j)] = "F"
                    changed = True

                elif ntop() and nleft():
                    G[(i, j)] = "F"
                    changed = True

                # J charackter if top and left or !right and !bottom and (top or left)
                if (top() and left()):
                    G[(i, j)] = "J"
                    changed = True
                elif nbottom() and nright():
                    G[(i, j)] = "J"
                    changed = True

                # 7 charackter if bottom and left or !right and !top and (bottom or left)
                if (bottom() and left()):
                    G[(i, j)] = "7"
                    changed = True
                elif ntop() and nright():
                    G[(i, j)] = "7"
                    changed = True

                # L charackter if top and right or !bottom and !left and (top or right)
                if (top() and right()):
                    G[(i, j)] = "L"
                    changed = True
                elif nbottom() and nleft():
                    G[(i, j)] = "L"
                    changed = True

    s = 0
    for x in range(n):
        for y in range(m):
            char = G[(x, y)]
            if (char in "|-7LJF"):
                base = COST[char]
                mult = (y*1000) + (x+1)
                s += base*mult
    return s


def part_2(G: defaultdict) -> int:
    return 0


def main() -> int:
    G: defaultdict = defaultdict(lambda: "#")
    for i in range(len(input_9)):
        for j in range(len(input_9[i])):
            G[(i, j)] = input_9[i][j]
    print(f"part1: {part_1(G,len(input_9), len(input_9[0]))}")
    # print(f"part2: {part_2(G)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
