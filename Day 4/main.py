"""
Link
https://adventofcode.com/2026/day/4

Puzzle Description
Part 1
One is given a text file where each line is a string of arbitrary 
length containing any combination of the following symbols: 
    - "r"
    - "o"
    - "y"
    - "g"
    - "b"
    - "v"
    - "?"

Each line is an instruction set for a printer that automatically 
repeats until the desired length. The question marks must be changed 
to a letter. Determine the shortest possible line for each instruction 
to get a consistently repeating pattern. Return the total number of 
instructions.

My Approach
While recognizing that this approach might not be the optimal one in 
regards to time complexity, I wanted to challenge myself with a 
recursive implementation for solving this puzzle. In the main function, 
I call recursive_probe() that maintains the shortest successful pattern 
while calling itself recursively until having replaced every "?" of the 
original instruction set. It then gets the shortest repeating string of 
the pattern and investigates its validity. If no valid substring is 
found, it returns and dismisses the original instruction set.
""" 

FILE_PATH = "Day 4/input.txt"
ELIGIBLE_CHARS = "roygbv"


def read_input(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read().splitlines()


def get_shortest_repeating_str(instruction_set: str) -> str:
    # Assume the minimal pattern length to be either the length of all 
    # unique letters in the instruction set or 1, whichever is bigger.
    guaranteed_min_length = max(1, len(set(instruction_set)))

    for length in range(guaranteed_min_length, len(instruction_set) + 1):
        pattern = instruction_set[:length]

        if is_valid(instruction_set, pattern):
            return pattern

    return instruction_set


def is_valid(original_str: str, minimal_pattern: str) -> bool:
    for index, letter in enumerate(original_str):
        looped_index = index % len(minimal_pattern)
        pattern_letter = minimal_pattern[looped_index]

        if letter != "?" and letter != pattern_letter:
            return False

        if pattern_letter == "?":
            return False

    return True


def recursive_probe(original_str: str,candidate_str: str) -> str:
    # Base case: all question marks have been replaced.
    if "?" not in candidate_str:
        return get_shortest_repeating_str(candidate_str)

    shortest_pattern = candidate_str

    # Recursive case: explore each possible replacement.
    for letter in ELIGIBLE_CHARS:
        new_candidate = candidate_str.replace("?", letter, 1)

        result = recursive_probe(
            original_str,
            new_candidate
        )

        if len(result) < len(shortest_pattern):
            shortest_pattern = result

        elif "?" in shortest_pattern:
            shortest_pattern = result

        # No non-empty pattern can be shorter than one character.
        if len(shortest_pattern) == 1:
            break

    return shortest_pattern


def main():
    instruction_sets = read_input(FILE_PATH)
    total = 0

    for sequence in instruction_sets:
        shortest_pattern = recursive_probe(
            sequence,
            sequence
        )

        total += len(shortest_pattern)

        print(f"{sequence} -> {shortest_pattern}")

    print(f"Puzzle answer: {total}")


if __name__ == "__main__":
    main()