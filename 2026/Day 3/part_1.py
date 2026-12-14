from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

input: list[str] = get_input(2026, 3)
show_input_con: bool = False

if show_input_con:
    show_input()

tree: str = '#'

width: int = len(input[0])
height: int = len(input)

square_count: int = 0

for y in range(height-1):
    for x in range(width-1):
        if input[x][y] == tree:
            size: int = 1
            while (x+size < width and y+size < height):
                if input[x+size][y] == tree and input[x][y+size] == tree and input[x+size][y+size] == tree:
                    square_count += 1
                size += 1

print(f"{square_count} square(s) found!")
