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
While recognizing that this approach might not be optimal with regard 
to time complexity, I wanted to challenge myself with a recursive 
implementation for solving this puzzle. In the main function, I call 
recursive_probe(), which recursively explores possible replacements 
for each "?" in the original instruction set while keeping track of 
the shortest valid pattern found. Once all question marks have been 
replaced, the function determines the shortest repeating pattern of 
the completed instruction set. If no shorter valid pattern exists, it 
returns the full-length candidate.
I improved efficiency dramatically by restricting the eligible 
replacement characters to those appearing in the original instruction 
set and terminating the search early whenever the theoretical minimum 
pattern length is reached.
""" 

FILE_PATH = "Day 4/input.txt"


def read_input(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read().splitlines()


def get_shortest_repeating_str(instruction_set: str, min_length: int) -> str:
    for length in range(min_length, len(instruction_set) + 1):
        pattern = instruction_set[:length]

        if is_valid(instruction_set, pattern):
            return pattern

    return instruction_set


def is_valid(original_str: str, pattern: str) -> bool:
    for index, letter in enumerate(original_str):
        looped_index = index % len(pattern)
        pattern_letter = pattern[looped_index]

        if letter != "?" and letter != pattern_letter:
            return False

        if pattern_letter == "?":
            return False

    return True


def recursive_probe(original_str: str,candidate_str: str, min_length: int, elgibile_letters: str) -> str:
    # Base case: all question marks have been replaced.
    if "?" not in candidate_str:
        return get_shortest_repeating_str(candidate_str, min_length)

    shortest_pattern = candidate_str

    # Recursive case: explore each possible replacement.
    for letter in elgibile_letters:
        new_candidate = candidate_str.replace("?", letter, 1)

        result = recursive_probe(
            original_str,
            new_candidate,
            min_length,
            elgibile_letters
        )

        if len(result) < len(shortest_pattern):
            shortest_pattern = result

        elif "?" in shortest_pattern:
            shortest_pattern = result

        # Break if no shorter pattern can be found.
        if len(shortest_pattern) == min_length:
            break

    return shortest_pattern


def main():
    instruction_sets = read_input(FILE_PATH)
    total = 0

    for sequence in instruction_sets:
        unique_chars = set(sequence)

        if "?" in unique_chars:
            unique_chars.remove("?")

        if not unique_chars:
            unique_chars = {"r"}

        eligible_letters = "".join(unique_chars)

        # Assume the minimal pattern length to be either the length of all 
        # unique letters in the instruction set or 1, whichever is bigger.
        min_length = max(1, len(unique_chars))

        shortest_pattern = recursive_probe(
            sequence,
            sequence,
            min_length,
            eligible_letters
        )

        total += len(shortest_pattern)

        print(f"{sequence} -> {shortest_pattern}")

    print(f"Puzzle answer: {total}")


if __name__ == "__main__":
    main()