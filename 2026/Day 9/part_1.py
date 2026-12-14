from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

def calculate_time(board: list[str]) -> int:
    cost: int = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            cost += time_to_print[board[i][j]] * (1 + i + (j*1000))

    return cost

def can_place_f(above: str, below: str, left: str, right: str) -> bool:
    if left in cannot_go_left and above in cannot_go_above:
        return True
    if below in ["|", "L", "J"] and right in ["7", "-", "J"]:
        return True
    return False

def can_place_7(above: str, below: str, left: str, right: str) -> bool:
    if above in cannot_go_above and right in cannot_go_right:
        return True
    if below in ["|", "L", "J"] and left in ["L", "-", "F"]:
        return True
    return False

def can_place_l(above: str, below: str, left: str, right: str) -> bool:
    if left in cannot_go_left and below in cannot_go_below:
        return True
    if above in ["|", "F", "7"] and right in ["J", "-", "7"]:
        return True
    return False

def can_place_j(above: str, below: str, left: str, right: str) -> bool:
    if right in cannot_go_right and below in cannot_go_below:
        return True
    if above in ["|", "7", "F"] and left in ["F", "-", "L"]:
        return True
    return False

def can_place_horizontal(above: str, below: str, left: str, right: str) -> bool:
    if right not in cannot_go_right and left not in cannot_go_left and left != '.' != right:
        return True
    if above in cannot_go_above and below in cannot_go_below:
        return True
    return False

def can_place_vertical(above: str, below: str, left: str, right: str) -> bool:
    if above not in cannot_go_above and below not in cannot_go_below and above != '.' != below:
        return True
    if right in cannot_go_right and left in cannot_go_left:
        return True
    return False

input: list[str] = get_input(2026, 9)
show_input_con: bool = False

if show_input_con:
    show_input()

new_board: list[str] = []

time_to_print: dict[str, int] = {
    "#": 0,
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

cannot_go_left: list[str] = ["J", "7", "|", "#"]
cannot_go_right: list[str] = ["L", "F", "|", "#"]
cannot_go_above: list[str] = ["J", "L", "-", "#"]
cannot_go_below: list[str] = ["7", "F", "-", "#"]

while new_board != input:
    new_board = []
    for line in input:
        new_board.append(line)

    #for line in new_board:
    #    print(line)
    #print()

    for i in range(len(new_board)):
        line = ""
        for j in range(len(new_board[i])):
            if new_board[i][j] != '.':
                line += new_board[i][j]
                continue
            above: str = '#'
            left: str = '#'
            right: str = '#'
            below: str = '#'

            if i-1 >= 0:
                above = new_board[i-1][j]
            if i+1 < len(new_board):
                below = new_board[i+1][j]
            if j-1 >= 0:
                left = new_board[i][j-1]
            if j+1 < len(new_board[i]):
                right = new_board[i][j+1]

            #print(f"input[{i}][{j}]: {input[i][j]}, above: {above}, below: {below}, left: {left}, right: {right}")

            if can_place_f(above, below, left, right):
                line += "F"
            elif can_place_7(above, below, left, right):
                line += "7"
            elif can_place_l(above, below, left, right):
                line += "L"
            elif can_place_j(above, below, left, right):
                line += "J"
            elif can_place_horizontal(above, below, left, right):
                line += "-"
            elif can_place_vertical(above, below, left, right):
                line += "|"
            else:
                line += new_board[i][j]
        input[i] = line

    #for line in input:
    #    print(line)
    #print("\n\n")


for line in input:
    print(line)

print(calculate_time(input))
