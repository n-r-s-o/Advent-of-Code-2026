"""
Link
https://adventofcode.com/2026/day/6

Puzzle Description
Assume there is a square grid of node values where each node can have 
up to 4 connecting nodes. The instructions follow this format:

    7-8
    6-9,8
    1-4,6
    5-7,6,2
    9-2,4
    3-1
    8-3

The initial number of a line is a node, and all the numbers that
follow are nodes that connect to it.

This would be the output corresponding to above instruction set:

    4--9--2
    |  |  |
    1--6--5
    |  |  |
    3--8--7

Find the center node of a given instruction set.

My Approach
After looking into what might be a suitable approach to the problem, I
learned about breadth first search (BFS) algorithms and how they can be 
applied to graph traversal. I defined the classes NodeCollection and 
Node to aid represent the grid. Retrieving each Node from 
NodeCollection where its number of connections to other Nodes equals 2 
allowed me to find the 4 corner nodes. The BFS could then be applied 
from each corner as a starting point, to see which Node they all have 
an equal distance to, since that Node would necessarily be the grid's 
center node.
"""

from collections import deque

from node_collection import NodeCollection, Node

FILE_PATH = "Day 6/input.txt"


def read_input(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="UTF-8") as f:
        return f.read().splitlines()


# Define a modified breadth first search algorithm that returns a
# dictionary mapping each node's value to its distance from the source.
def bfs(nodes: NodeCollection, source: Node) -> dict[int, int]:
    data_structure = deque()
    source.visited = True
    data_structure.append((source, 0))

    distances = {}

    # Loop through all the Node objects in data_structure until it runs
    # out.
    while data_structure:
        current, distance = data_structure.popleft()

        distances[current.value] = distance

        # Visit all the unvisited neighbours of the current node.
        for node in current.connections:
            if not node.visited:
                node.visited = True
                data_structure.append((node, distance + 1))

    nodes.reset_visited()

    return distances


def find_center_node(
    corner_nodes: list[Node], node_collection: NodeCollection
) -> int | None:
    bfs_dicts: list[dict] = []

    for node in corner_nodes:
        search_result = bfs(node_collection, node)
        bfs_dicts.append(search_result)

    equidistant = {}

    # Populate the dictionary equidistant with all node values as keys,
    # and set their distance to -1 if the corner nodes aren't equally
    # distant to it.
    for bfs_dict in bfs_dicts:
        for key, value in bfs_dict.items():
            if key not in equidistant:
                equidistant[key] = value

            else:
                if equidistant[key] == -1:
                    continue

                elif equidistant[key] != value:
                    equidistant[key] = -1

                elif equidistant[key] == value:
                    pass

    for key, value in equidistant.items():
        if value != -1:
            return key


def main():
    instructions = read_input(FILE_PATH)
    node_collection = NodeCollection()
    node_collection.populate(instructions)

    corner_nodes = [
        node
        for node in node_collection.all_nodes.values()
        if len(node.connections) == 2
    ]

    center_node_value = find_center_node(corner_nodes, node_collection)

    if center_node_value is not None:
        print(f"Center node: {center_node_value}")

    else:
        print("No center node could be found.")


if __name__ == "__main__":
    main()
