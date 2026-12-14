from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

input: list[str] = get_input(2026, 8)
show_input_con: bool = True

if show_input_con:
    show_input()

seed: str = input[0].split(" ")[1]
pass_start: int = int(input[1].split(" ")[2])
pass_length: int = int(input[2].split(" ")[2])

pos: int = 1

while len(seed) < pass_start + pass_length:
    seed_copy: str = ""
    for i in range(pos, pos*2):
        seed_copy += seed[i-1]
    pos += 1

    seed += seed_copy[::-1]

answer: str = ""

for i in range(pass_start, pass_start + pass_length):
    answer += seed[i-1]

print(f"Answer: {answer}")
