from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

import time

input: list[str] = get_input(2026, 3)
show_input_con: bool = False

if show_input_con:
    show_input()

tree: str = '#'

width: int = len(input[0])
height: int = len(input)

square_count: int = 0

start = time.time()

for y in range(height-1):
    for x in range(width-1):
        if input[y][x] == tree:
            size: int = 1
            while (size < width and size < height):
                for offset in range(size):
                    x_offset: int = size - offset
                    y_offset: int = offset
                    if 0 <= x+x_offset < width and 0 <= y+y_offset < height and 0 <= x-y_offset < width and 0 <= y+x_offset < height: #Check if still in board
                        if input[y+y_offset][x+x_offset] == tree and input[y+x_offset][x-y_offset] == tree: #Check if tree at coordinate
                            last_tree_x_offset: int = (y+x_offset) - (y+y_offset)
                            last_tree_y_offset: int = (x-y_offset) - (x+x_offset)
                            if 0 <= y-last_tree_y_offset < height and 0 <= x+last_tree_x_offset < width: #Check if still in board
                                if input[y-last_tree_y_offset][x+last_tree_x_offset] == tree: #Check if tree at coordinate
                                    square_count += 1
                size += 1

end = time.time()

print(f"{square_count} square(s) found in {end-start} seconds.")
