"""
Link
https://adventofcode.com/2026/day/3

Puzzle Description
Part 1
Given a text file containing only "." and "#" symbols, where "." 
represents ground and "#" represents a tree, count how many times four 
"#" symbols could represent the corners of a perfect square.

My Approach
I decided to give each tree an x and y coordinate as a tuple of ints, 
and to store these in one list per x-axis contained in a forest list.
Each pair of trees in each x-axis is then compared against each other to 
see which matching tuple pairs they would need in a corresponding x-axis 
to make a perfect square.
    Devised formula:
    Let grid position A be the top left of the square, grid position B 
    be the top right, C be the bottom left, and D be the bottom right.

    A..B..
    ......
    ......
    C..D..

    AB_x = the x-axis of A and B
    CD_x = the x-axis of C and D
    AC_y = the y-axis of A and C
    BD_y = the y-axis of B and D

    A = (AB_x, AC_y)
    B = (AB_x, BD_y)
    C = (CD_x, AC_y)
    D = (CD_x, BD_y)

    CD_x = AB_x + (BD_y - AC_y)
"""

from collections import deque

FILE_PATH = "Day 3/input.txt"


def read_input(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="UTF-8") as f:
        return f.read().splitlines()


def get_tree_coordinates(forest_scheme: list[str]) -> list[list[tuple[int, int]]]:
    trees: list[list] = []
    same_x_axis: list[tuple[int, int]] = []
    x = 0

    for x_axis in forest_scheme:
        y = 0

        for item in x_axis:
            if item == "#":
                same_x_axis.append((x, y))

            y += 1

        trees.append(same_x_axis.copy())
        same_x_axis.clear()

        x += 1

    return trees


def main():
    forest_scheme = read_input(FILE_PATH)
    forest = get_tree_coordinates(forest_scheme)
    square_pattern_count = 0

    for x_axis in forest:
        if len(x_axis) >= 2:
            axis_deque = deque(x_axis)

            for tree_A in x_axis:
                axis_deque.popleft()

                # If tree_A is the last tree in the treeline, break the 
                # loop and go to the next treeline.
                if len(axis_deque) == 0:
                    break

                AB_x = tree_A[0]
                AC_y = tree_A[1]

                for tree_B in axis_deque:
                    BD_y = tree_B[1]

                    difference = BD_y - AC_y
                    CD_x = AB_x + difference

                    tree_C = (CD_x, AC_y)
                    tree_D = (CD_x, BD_y)

                    if CD_x < len(forest):
                        next_axis = forest[CD_x]

                        if tree_C in next_axis and tree_D in next_axis:
                            square_pattern_count += 1

    print(f"Square count: {square_pattern_count}")
 
 
if __name__ == "__main__":
    main()