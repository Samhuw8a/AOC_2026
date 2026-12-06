from __future__ import annotations
from utils.all import *
from utils.modules import *

input_6 = read_input_line("test_06", sep="\n")
input_6 = read_input_line(6, sep="\n")

def BFS_walk(G: defaultdict, k: int, start: int) -> set[int]:
    found: set[int] = {start}
    reachable: set[int] = set()
    S = deque([(start, 0)])
    while S:
        node, depth = S.popleft()
        if depth == k:
            reachable.add(node)
            continue
        for n in G[node]:
            if n not in found:
                found.add(n)
                S.append((n, depth + 1))

    return reachable


def part_1(connections: list[str]) -> int:
    G: defaultdict = defaultdict(set)
    for conn in connections:
        u = int(conn.split("-")[0])
        vs = conn.split("-")[1].split(",")
        for v in vs:
            G[u].add(int(v))
            G[int(v)].add(u)

    n = sqrt(len(G.keys()))
    # print(n)
    # get all 4 corners and find the intersection of BFS() with len (n//2)-2 from all 4 corners
    # print(BFS_walk(G,3,4))
    corners = []
    for el in G.keys():
        if len(G[el]) == 2:
            corners.append(el)

    length = int(n-1)
    # print(length)
    corner_sets = mapl(lambda c: BFS_walk(G, length, c), corners)

    middle = set.intersection(*corner_sets)
    # print(corner_sets)
    # print(middle)
    return list(middle)[0]


def part_2(instr: list[str]) -> int:
    return 0


def main() -> int:
    # print(instr[4](173))
    connections = mapl(str, input_6)
    print(f"part1: {part_1(connections)}")
    # print(f"part2: {part_2(instr)}")
    return 0


"""

vg?????gg
vggvggvgg

"""

if __name__ == "__main__":
    raise SystemExit(main())
