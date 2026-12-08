from __future__ import annotations
from utils.all import *
from utils.modules import *

input_7 = read_input_line("test_07", sep="\n")
input_7 = read_input_line(7, sep="\n")


CORD = list[int]


class Cords():
    name: str
    cords: CORD
    relative_to: list[str]

    def __init__(self, text: str) -> None:
        parts = text.split(" ")
        self.name = parts[0]
        if parts[2] == "at":
            self.relative_to = []
            self.cords = list(map(int, parts[3].split(",")))  # type:ignore
        elif parts[2] == "between":
            self.cords = [-1, -1]
            self.relative_to = [parts[3], parts[5]]

        elif parts[3] == "from":
            self.cords = list(map(int, parts[2].split(",")))  # type:ignore
            self.relative_to = [parts[4]]

    def __repr__(self) -> str:
        return f"Cords {self.name}: {self.cords} relative to {self.relative_to}"


def middle(a: CORD, b: CORD) -> CORD:
    ax, ay = a
    bx, by = b
    dx = bx-ax
    dy = by-ay

    x = ax + dx//2
    y = ay + dy//2
    return [x, y]


def do_the_coordinate_walk(IDs: dict[str, Cords], node: Cords) -> Cords:
    if len(node.relative_to) == 0:
        return node
    elif len(node.relative_to) == 1:
        other = do_the_coordinate_walk(IDs, IDs[node.relative_to[0]])
        node.cords[0] += other.cords[0]  # type:ignore
        node.cords[1] += other.cords[1]  # type: ignore
        node.relative_to = []
        return node
    elif len(node.relative_to) == 2:
        other1 = do_the_coordinate_walk(IDs, IDs[node.relative_to[0]])
        other2 = do_the_coordinate_walk(IDs, IDs[node.relative_to[1]])
        node.cords = middle(other1.cords, other2.cords)  # type:ignore
        node.relative_to = []
        return node

    raise NotImplementedError("how did we get here")


def part_1(locations: list[Cords], IDs: dict[str, Cords]) -> CORD:
    result = do_the_coordinate_walk(IDs, IDs["SHOVEL"]).cords
    # for i in IDs.keys():
    # print(IDs[i])
    # print()
    # print(do_the_coordinate_walk(IDs, IDs["C"]))
    return result


def part_2(locations: list[Cords], IDs: dict[str, Cords]) -> CORD:
    # complete reverse dependancies
    G: defaultdict = defaultdict(set)
    for loc in locations:
        for i in loc.relative_to:
            G[loc.name].add(i+"|F")
            G[i].add(loc.name+"|R")
    # do BFS from X and add to list in visited order
    # then evaluate all nodes in the list in reverse Order
    seen: list[str] = []
    S: deque = deque(list(G["X"]))
    while S:
        node: str
        direction: str
        node, direction = S.popleft().split("|")
        seen.append(node+direction)

    return []


def main() -> int:
    locations = mapl(Cords, input_7)
    IDs: dict = {x.name: x for x in locations}
    # for i in IDs.keys():
    # print(IDs[i])
    # print()
    # print(IDs)
    print(f"part1: {part_1(locations, IDs)}")
    print(f"part2: {part_2(locations, IDs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
