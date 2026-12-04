"""
Link
https://adventofcode.com/2026/day/1

Puzzle Description
Part 1
Given a txt file with each line consisting of an integer ID, find the 
three most common IDs and multiply their values.
Part 2
Find the three least common IDs and multiply their values.

My Approach
To maintain high efficiency, I avoid looping through the initial input 
file more than once, and I count the frequency as I go. By using a 
dictionary for the IDs and their counts, I ensure that the data remains 
accessible and easily modifiable should I wish to continue counting.
For part 2, I simply remove the "reverse=True" argument from "sorted()".
"""

FILE_PATH = "Day 1/input.txt"

def read_input(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.readlines()

def count_frequency(input: list[str]) -> dict[str, int]:
    id_dict = {}

    for id in input:
        id = id.strip()
        count = id_dict.get(id)

        # If an ID count doesn't already exist in the dictionary of IDs, 
        # add it and set it to 1.
        if not count:
            id_dict[id] = 1

        # If an ID count already exists in the dictionary of IDs, simply 
        # increase it by 1.
        else:
            count += 1
            id_dict[id] = count

    return id_dict

def main():
    input = read_input(FILE_PATH)
    id_frequency_dict = count_frequency(input)

    # Sort the dictionary items by the value of each key value pair. The  
    # argument "key=lambda x: x[1]" can be read as "for each item, sort them
    # by their second property"
    sorted_by_frequency = sorted(
        id_frequency_dict.items(), 
        key=lambda x: x[1],
        reverse=True
    )    

    most_common_ids: list[int] = []

    for (id, count) in sorted_by_frequency:
        most_common_ids.append(int(id))

        if len(most_common_ids) == 3:
            break

    puzzle_answer_key = most_common_ids[0] * most_common_ids[1] * most_common_ids[2]

    print(f"Most common IDs: {most_common_ids}")
    print(f"Puzzle answer key: {puzzle_answer_key}")

if __name__ == "__main__":
    main()