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
For part 2, I simply remove the "reverse=True" argument from the lambda.
"""

FILE_PATH = "Day 1/input.txt"

def read_input(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.readlines()

def count_frequency(input: list) -> dict:
    id_dict: dict[str, int] = {}

    for id in input:
        id = id.strip()
        key = id_dict.get(id)

        # If an ID doesn't already exist in the dictionary of IDs, add 
        # it and set its frequency to 1.
        if not key:
            id_dict[id] = 1

        # If the ID already exists in the dictionary of IDs, simply 
        # increase its frequency value by 1.
        else:
            count = id_dict.get(id)

            if count:
                count += 1
                id_dict[id] = count

    return id_dict

def main():
    input = read_input(FILE_PATH)
    id_frequency_dict = count_frequency(input)

    sorted_by_frequency = sorted(id_frequency_dict.items(), key=lambda x: x[1], reverse=True)    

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