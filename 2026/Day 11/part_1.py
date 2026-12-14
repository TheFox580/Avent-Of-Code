from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

def process_line(line: str, acc: int) -> int:

    passed_condition: bool = True
    line_split: list[str] = line.split(" ")

    if "if" in line:
        passed_condition = False

        if line_split[7] == '>':
            passed_condition = acc > int(line_split[8])
        elif line_split[7] == '<':
            passed_condition = acc < int(line_split[8])


    if passed_condition:
        if line_split[3] == '+':
            acc += int(line_split[4])
        elif line_split[3] == '-':
            acc = int(line_split[2]) - acc

    return acc

input: list[str] = get_input(2026, 11)
show_input_con: bool = True

if show_input_con:
    show_input()

acc: int = 2026

for line in input:
    acc = process_line(line, acc)


print(acc)
