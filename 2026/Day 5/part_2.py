from custom_aoc_library.get_input import get_input
from custom_aoc_library.submit import submit

from math import floor

def button_press(current_string: str, button_pressed: str):
    if button_pressed == "[bksp]":
        if int(current_string) < 10:
            current_string = '0'
        else:
            current_string = current_string[:-1]

    elif button_pressed == "[oct]":
        current_string = f"{oct(int(current_string))}"[2:]

    elif button_pressed[1] == '*':
        current_string = f"{int(current_string) * int(button_pressed[2])}"

    elif button_pressed[1] == '/':
        current_string = f"{floor(int(current_string) / int(button_pressed[2]))}"

    elif button_pressed[2] == '-':
        current_string = current_string.replace(button_pressed[1], button_pressed[4])

    else:
        if current_string == '0':
            current_string = button_pressed[1]
        else:
            current_string += button_pressed[1]


    return current_string


input: list[str] = get_input(2026, 5)
show_input: bool = False

if show_input:
    print(f"Input: {input}")

buttons = input[0]

buttons = buttons.split(" ")

answers: list[str] = ["0"]

out_of_options: bool = False

while not out_of_options:
    new_answers: list[str] = []
    for answer in answers:
        for button in buttons:
            current_answer: str = button_press(answer, button)

            if len(current_answer) > 4:
                continue

            if current_answer not in answers and current_answer not in new_answers:
                new_answers.append(current_answer)

    if len(new_answers) == 0:
        out_of_options = True
        break

    answers.extend(new_answers)

final_answer: int = 0

for answer in answers:
    final_answer += int(answer)

answers.sort(key=lambda val: int(val))
print(answers)

print(final_answer)
