class Robot:
    __travel_distance: int = 0
    program: str
    waypoint_order: str

    def __init__(self, program: str, waypoint_order: str = "roygbv"):
        self.program = program
        self.waypoint_order = waypoint_order

    def get_travel_distance(self) -> int:
        if self.__travel_distance == 0:
            distance = self.__calculate_distance()
            self.__travel_distance = distance

        return self.__travel_distance

    def set_program(self, waypoint_order: str) -> None:
        self.waypoint_order = waypoint_order
        self.__travel_distance = 0

    def __calculate_distance(self) -> int:
        remaining_waypoints = list(self.program)
        waypoint_loop = list(self.waypoint_order * 5)
        travel_distance = 0

        # Remove the very first waypoint from the loop, since that is 
        # where the Robot starts.
        waypoint_loop.pop(0)

        while remaining_waypoints:
            # Ensure that the waypoint loop never runs out.
            if len(waypoint_loop) < len(self.waypoint_order):
                waypoint_loop += list(self.waypoint_order * 5)

            next_stop = remaining_waypoints.pop(0)
            arrived = False
            temp_distance = 0

            while not arrived:
                next = waypoint_loop.pop(0)

                if next_stop == next:               
                    arrived = True

                temp_distance += 1

            travel_distance += temp_distance

        return travel_distance