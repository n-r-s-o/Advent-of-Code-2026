from Robot import *
"""
Link
https://adventofcode.com/2026/day/2

Puzzle Description
Part 1
There is an infinitely repeating series of waypoints, in which each 
waypoint type is represented as a letter in the string "roygbv". A 
robot can be given a program of any mix of these waypoints, where each 
consecutive letter represents the next waypoint to traverse to. The 
distance is noted down as the amounts of waypoints traversed to get to 
the next appropriate waypoint.
Given a program file for one of these robots as a single string, 
calculate the distance it will need to traverse to complete the 
circuit. 

My Approach
Given the nature of the description, it seemed natural to make a Robot 
class to gather the functionality related to robots in one place. For 
flexibility, I added support for not only different programs, but also 
for inputting a different waypoint order. To maintain efficiancy, I 
deemed that it was best to convert the strings to lists, since strings 
are immutable and cannot match the efficiency of the pop() method that  
lists have.
"""

FILE_PATH = "Day 2/input.txt"

def read_input(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="UTF-8") as f:
        return f.read().splitlines()

def main():
    input = read_input(FILE_PATH)[0]
    robot = Robot(program=input)
    print(robot.get_travel_distance())
    
if __name__ == "__main__":
    main()