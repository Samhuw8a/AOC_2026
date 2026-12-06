from __future__ import annotations
from utils.all import *
from utils.modules import *
import numpy as np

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


def BFS_dist(G: defaultdict, start: int, end: int) -> tuple[list[int], int]:
    found: set[int] = {start}
    S: deque = deque([(start, 0, [])])
    while S:
        node, depth, visited = S.popleft()
        if node == end:
            return visited, depth

        for n in G[node]:
            if n not in found:
                found.add(n)
                nvisited = visited.copy()
                nvisited.append(n)
                S.append((n, depth + 1, nvisited))

    print("aöäsdklfjaösldkfjaösdlkfjasöldfkjasdölfkjasdfölkjasdfasddfö")
    return [], -1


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


def get_cords(Cords: defaultdict, p: int) -> tuple[int, int]:
    for cord, val in Cords.items():
        if val == p:
            return cord
    return (-1, -1)


def coordinate_transform(Cords: defaultdict, np1: tuple[int, int], np2: tuple[int, int], np3: tuple[int, int], p: tuple[int, int]) -> tuple[int, int]:
    """
    This was writen by a Clanker as i did not have the motivation to
    write down code for a general coordinate space transform
    """
    p1 = get_cords(Cords, 1)
    p2 = get_cords(Cords, 2)
    p3 = get_cords(Cords, 3)

    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    u1, v1 = np1
    u2, v2 = np2
    u3, v3 = np3

    # Basis vectors in source space
    dx1, dy1 = x2 - x1, y2 - y1
    dx2, dy2 = x3 - x1, y3 - y1

    det = dx1 * dy2 - dx2 * dy1
    if det == 0:
        raise ValueError("Reference points p1, p2, p3 are collinear.")

    # Basis vectors in target space
    du1, dv1 = u2 - u1, v2 - v1
    du2, dv2 = u3 - u1, v3 - v1

    # Coordinates of p relative to p1 expressed in the (p2 - p1, p3 - p1) basis
    dx, dy = p[0] - x1, p[1] - y1
    num_a = dx * dy2 - dy * dx2
    num_b = dx1 * dy - dy1 * dx

    num_u = num_a * du1 + num_b * du2
    num_v = num_a * dv1 + num_b * dv2

    u = u1 + (num_u // det if num_u % det == 0 else round(num_u / det))
    v = v1 + (num_v // det if num_v % det == 0 else round(num_v / det))

    return (u, v)


def part_2(connections: list[str]) -> tuple[int, int]:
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

    # assign coordinates to corners

    Cords: defaultdict = defaultdict(int)
    Cords[(0, 0)] = corners[0]

    # get distance to other corners to find which are connected by a side
    # then walk and assign x and y cords to these edges
    distances = mapl(lambda x: BFS_dist(G, corners[0], x), corners[1:])
    connected_edges = filterl(lambda x: x[1] == int(n)-1, distances)

    for d, node in enumerate(connected_edges[0][0]):  # Y-Axis
        Cords[(0, d+1)] = node

    for d, node in enumerate(connected_edges[1][0]):  # X-Axis
        Cords[(d+1, 0)] = node

    for j in range(0, int(n)):
        last = Cords[(j+1, 0)]
        for i in range(1, int(n)):
            nodes_in_common = list(set.intersection(G[Cords[(j, i)]], G[last]))
            if len(nodes_in_common) == 0:
                break
            node = filterl(lambda x: x not in Cords.values(), nodes_in_common)[0]
            # print(node)
            Cords[(j+1, i)] = node
            last = node
    # print(Cords)
    # find coordinates for id 1,2 & 3
    # calculate transformation
    # get coordinate for 2026 and transform it
    p2026 = get_cords(Cords, 2026)
    # p2026 = get_cords(Cords, 7)

    # print(p2026)
    result = coordinate_transform(Cords, (47, 30), (29, 59), (56, 35), p2026)
    # result = coordinate_transform(Cords, (11, 20), (10, 22), (12, 20), p2026)
    return result


def main() -> int:
    # print(instr[4](173))
    connections = mapl(str, input_6)
    # print(f"part1: {part_1(connections)}")
    print(f"part2: {part_2(connections)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
