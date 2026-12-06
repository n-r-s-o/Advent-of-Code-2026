from collections import deque


class Robot:
    __program: str
    __waypoint_order: str
    __travel_distance: int

    def __init__(self, program: str, waypoint_order: str = "roygbv"):
        self.__program = program
        self.__waypoint_order = waypoint_order
        self.__travel_distance = 0

    def get_travel_distance(self) -> int:
        if self.__travel_distance == 0:
            distance = self.__calculate_distance()
            self.__travel_distance = distance

        return self.__travel_distance

    def set_program(self, program: str) -> None:
        self.__program = program
        self.__travel_distance = 0

    def set_waypoint_order(self, waypoint_order: str) -> None:
        self.__waypoint_order = waypoint_order
        self.__travel_distance = 0

    def __calculate_distance(self) -> int:
        remaining_waypoints = deque(self.__program)
        waypoint_loop = deque(self.__waypoint_order * 5)
        waypoint_loop_copy = waypoint_loop.copy()
        travel_distance = 0

        # Remove the very first waypoint from the loop, since that is 
        # where the Robot starts.
        waypoint_loop.popleft()

        while remaining_waypoints:
            # Ensure that the waypoint loop never runs out.
            if len(waypoint_loop) < len(self.__waypoint_order):
                waypoint_loop += waypoint_loop_copy

            next_stop = remaining_waypoints.popleft()
            arrived = False
            temp_distance = 0

            while not arrived:
                next = waypoint_loop.popleft()

                if next_stop == next:               
                    arrived = True

                temp_distance += 1

            travel_distance += temp_distance

        return travel_distance