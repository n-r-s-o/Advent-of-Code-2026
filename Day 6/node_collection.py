class NodeCollection:
    def __init__(self) -> None:
        self.all_nodes: dict[int, Node] = {}

    def add_node(self, value: int) -> None:
        if value not in self.all_nodes:    
            self.all_nodes[value] = (Node(value))

    def connect_nodes(self, first: int, second: int) -> None:
        self.add_node(first)
        self.add_node(second)

        first_node = self.all_nodes[first]
        second_node = self.all_nodes[second]

        first_node.add_connection(second_node)

    def reset_visited(self) -> None:
        for node in self.all_nodes.values():
            node.visited = False

    def populate(self, instructions: list[str]) -> None:
        for instruction in instructions:
            initial_num = ""
            connections = []

            for i, char in enumerate(instruction):
                if char == "-":
                    # If there are multiple connecting points, populate 
                    # connection_set with all of them.
                    if "," in instruction:
                        connection_values = instruction[i + 1:].split(",")

                        for value in connection_values:
                            connections.append(int(value))

                    # If there's just one connecting point, populate 
                    # connection_set with only that one.
                    else:
                        connections.append(int(instruction[i + 1:]))

                    break

                else:
                    initial_num += char

            new_node_value = int(initial_num)

            self.add_node(new_node_value)

            for value in connections:
                self.add_node(value)
                self.connect_nodes(new_node_value, value)


class Node:
    def __init__(self, value: int) -> None:
        self.value = value
        self.visited = False
        self.connections = []

    def add_connection(self, obj: Node) -> None:
        if obj not in self.connections:
            self.connections.append(obj)

        if self not in obj.connections:
            obj.add_connection(self)

    def __eq__(self, obj: object) -> bool:
        if isinstance(obj, int):
            return obj == self.value
        
        if isinstance(obj, Node):
            return obj.value == self.value

        return False

    def __repr__(self) -> str:
        return str(self.value)