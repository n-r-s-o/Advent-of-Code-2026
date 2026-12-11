"""
Link
https://adventofcode.com/2026/day/5

Puzzle Description
Part 1
Given a string representation of all the buttons on a special 
microwave, where each button performs a certain operation, calculate 
the sum of all unique possible numerical outcomes from three button 
presses.

My Approach
Given the short number of buttons represented in my input (a total of 
nine), the most reasonable approach seemeed to be to write each 
button's operation as a distinct function. A list of these functions 
could then be passed to product() from itertools to determine every 
possible combination.
""" 

from itertools import product

# [/3] [*9] [1->9] [*6] [bksp] [oct] [3] [0->9] [6]

def divide_by_three(n: int) -> int:
    return n // 3


def multiply_by_nine(n: int) -> int:
    return n * 9


def ones_to_nines(n: int) -> int:
    text = str(n).replace("1", "9")
    return int(text)


def multiply_by_six(n: int) -> int:
    return n * 6


def backspace(n: int) -> int:
    if n == 0:
        return 0
    
    elif len(str(n)) == 1:
        return 0

    else:
        text = str(n)
        return int(text[0:len(text)-1])


def octal(n: int) -> int:
    text = str(oct(n))[2:]
    return int(text)


def three(n: int) -> int:
    return int(str(n) + "3")


def zeroes_to_nines(n: int) -> int:
    text = str(n).replace("0", "9")
    return int(text)


def six(n: int) -> int:
    return int(str(n) + "6")


def main():
    operations = [
        divide_by_three,
        multiply_by_nine,
        ones_to_nines,
        multiply_by_six,
        backspace,
        octal,
        three,
        zeroes_to_nines,
        six
        ]

    possible_outcomes: set[int] = set()
    
    for combination in product(operations, repeat=3):
        value = 0

        for operation in combination:
            value = operation(value)

        possible_outcomes.add(value)
    
    print(f"Possible outcomes: {sorted(possible_outcomes)}")
    print(f"Puzzle answer: {sum(possible_outcomes)}")


if __name__ == "__main__":
    main()