from __future__ import annotations
from utils.all import *
from utils.modules import combinations

input_3 = read_input_line("test_03", sep="\n")
input_3 = read_input_line(3, sep="\n")


def part_1(trees: set[tuple[int, int]], n: int) -> int:
    # print(trees)
    count = 0
    for square_len in range(1, n):
        for i in range(n):
            for j in range(n):
                corners = {(i, j),
                           (i+square_len, j),
                           (i, j+square_len),
                           (i+square_len, j+square_len)}
                if corners.issubset(trees):
                    # print(corners)
                    count += 1
    return count


def taxicab_dist(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0]-b[0])+abs(a[1]-b[1])


def part_2(trees: set[tuple[int, int]], n: int) -> int:
    count = 0
    found: set = set()

    # it aint much but its Honest O(n!/(n-2)!) work
    for c1, c2 in combinations(list(trees), 2):
        x_offset = c2[0]-c1[0]
        y_offset = c2[1]-c1[1]
        for sign in (1, -1):
            c3 = (c1[0] + (sign*y_offset), c1[1]-(sign*x_offset))
            c4 = (c2[0] + (sign*y_offset), c2[1]-(sign*x_offset))
            if c3 in trees and c4 in trees:
                corners = tuple(sorted((c1, c2, c3, c4)))
                if corners in found or len(set(corners)) != 4:
                    continue
                found.add(corners)

                # print(dist)
                # print(c1, c2, "|", c3, c4)
                count += 1
    return count


def main() -> int:
    trees = set([(i, j) for i in range(len(input_3))
                 for j in range(len(input_3[0])) if input_3[i][j] == "#"])  # type: ignore
    print(f"part1: {part_1(trees, len(input_3))}")
    print(f"part2: {part_2(trees, len(input_3))}")
    return 0


"""
#.###
.##.#
##.##
.#.#.
.##.#


3
(1, 2) (0, 0) | (3, 3) (2, 1)  T
X....
..X..
.X...
...X.
.....


2
(1, 2) (0, 3) | (2, 3) (1, 4)  T

...X.
..X.X
...X.
.....
.....


3
(1, 2) (2, 0) | (3, 3) (4, 1)  T

.....
..X..
X....
...X.
.X...


3
(2, 1) (0, 2) | (4, 2) (2, 3)  T

..X..
.....
.X.X.
.....
..X..


3
(2, 1) (0, 2) | (3, 3) (1, 4)  T

..X..
....X
.X...
...X.
.....


2
(0, 0) (1, 1) | (2, 0) (3, 1)  T

X....
.X...
X....
.X...
.....


3
(0, 0) (0, 3) | (2, 1) (2, 4)  T

X..X.
.....
.X..X
.....
.....


2
(3, 1) (3, 3) | (4, 2) (4, 4)  T

.....
.....
.....
.X.X.
..X.X


3
(1, 1) (0, 3) | (4, 1) (3, 3)  T

...X.
.X...
.....
...X.
.X...


3
(1, 1) (1, 4) | (4, 1) (4, 4)  T

.....
.X..X
.....
.....
.X..X


3
(2, 0) (2, 3) | (4, 1) (4, 4)  T

.....
.....
X..X.
.....
.X..X


4
(2, 0) (0, 2) | (4, 2) (2, 4)  T

..X..
.....
X...X
.....
..X..

"""

if __name__ == "__main__":
    raise SystemExit(main())
