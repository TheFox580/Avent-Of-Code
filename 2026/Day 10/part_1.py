from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

UP: str = 'U'
DOWN: str = 'D'
LEFT: str = 'L'
RIGHT: str = 'R'
ROBOT: str = '@'
WALL: str = '#'
PATH: str = '.'
SHELTER: str = 'S'
VISITED: str = '|'

maze_map: dict[str, int] = {
    WALL: 0,
    PATH: 1,
    VISITED: 2,
    ROBOT: 3,
    SHELTER: 4
}

reverse_maze_map: dict[int, str] = {
    0: WALL,
    1: PATH,
    2: VISITED,
    3: ROBOT,
    4: SHELTER
}

def replace_mazes(maze_set: list[str]) -> list[list[int]]:
    new_maze_set: list[list[int]] = []
    for line in maze_set:
        new_line: list[int] = []
        for char in line:
            new_line.append(maze_map[char])

        new_maze_set.append(new_line)

    return new_maze_set

def get_robot_locations(maze_set: list[list[int]]) -> list[list[int]]:
    locations: list[list[int]] = []

    for y in range(len(maze_set)):
        for x in range(len(maze_set[y])):
            if maze_set[y][x] == maze_map[ROBOT]:
                locations.append([y, x])

    return locations

def get_possible_directions(maze_set: list[list[int]], location: list[int]):
    directions: list[str] = []

    y: int = location[0]
    x: int = location[1]

    dont_go: list[int] = [maze_map[WALL], maze_map[VISITED]]

    #Check if loc is OOB
    if y-1 >= 0 and maze_set[y-1][x] not in dont_go:
        directions.append(UP)

    if y+1 < len(maze_set) and maze_set[y+1][x] not in dont_go:
        directions.append(DOWN)

    if x-1 >= 0 and maze_set[y][x-1] not in dont_go:
        directions.append(LEFT)

    if x+1 < len(maze_set[y]) and maze_set[y][x+1] not in dont_go:
        directions.append(RIGHT)

    return directions

def simulate_robot(maze_set:list[list[int]], robot_location: list[int], directions: list[str]) -> bool:
    directions_copy: list[str] = directions.copy()
    while len(directions_copy) > 0:
        direction = directions_copy.pop(0)
        move_res = move(maze_set, robot_location, direction, simulation=True)
        robot_location = move_res[1]

    y: int = robot_location[0]
    x: int = robot_location[1]

    return maze_set[y][x] == maze_map[SHELTER]


def move(maze_set:list[list[int]], robot_location: list[int], direction: str, simulation: bool = False) -> tuple[bool, list[int]]:
    y: int = robot_location[0]
    x: int = robot_location[1]

    maze_set[y][x] = maze_map[VISITED]
    on_shelter: bool = False

    if direction == DOWN:
        on_shelter = maze_set[y+1][x] == maze_map[SHELTER]
        if not simulation:
            maze_set[y+1][x] = maze_map[ROBOT]
        robot_location = [y+1, x]

    elif direction == UP:
        on_shelter = maze_set[y-1][x] == maze_map[SHELTER]
        if not simulation:
            maze_set[y-1][x] = maze_map[ROBOT]
        robot_location = [y-1, x]

    elif direction == LEFT:
        on_shelter = maze_set[y][x-1] == maze_map[SHELTER]
        if not simulation:
            maze_set[y][x-1] = maze_map[ROBOT]
        robot_location = [y, x-1]

    elif direction == RIGHT:
        on_shelter = maze_set[y][x+1] == maze_map[SHELTER]
        if not simulation:
            maze_set[y][x+1] = maze_map[ROBOT]
        robot_location = [y, x+1]

    return (on_shelter, robot_location)

def search(maze_set:list[list[int]], robot_location: list[int]) -> list[str]:
    directions: list[str] = get_possible_directions(maze_set, robot_location)

    moves: list[str] = []

    if len(directions) == 1:
        moves.append(directions[0])
        move_res = move(maze_set, robot_location, directions[0])
        if move_res[0]:
            return moves

        robot_location = move_res[1]

        moves.extend(search(maze_set, robot_location))
    elif len(directions) > 1:
        moves_done: list[list[str]] = []


        map_copy: list[list[int]] = []

        for line in maze_set:
            nl: list[int] = []
            for spot in line:
                nl.append(spot)
            map_copy.append(nl)

        for direction in directions:

            robot_location_copy: list[int] = [robot_location[0], robot_location[1]]

            moves_copy: list[str] = [direction]
            move_res = move(map_copy, robot_location_copy, direction)
            if move_res[0]:
                break
            robot_location_copy = move_res[1]


            moves_copy.extend(search(map_copy, robot_location_copy))

            moves_done.append(moves_copy)

        for moves_list in moves_done:
            if simulate_robot(maze_set, robot_location, moves_list):
                moves.extend(moves_list)
                break

    return moves

def show_map(maze_set:list[list[int]]) -> None:
    for line in maze_set:
        for spot in line:
            print(reverse_maze_map[spot], end="")
        print()

input: list[str] = get_input(2026, 10)
show_input_con: bool = True

#input = [
#    "###################",
#    "#@#...#@....#@....#",
#    "#.#.#.#.###.#.#####",
#    "#...#.#.#.#.#.#...#",
#    "#.#####.#.#.#.#.#.#",
#    "#....S#...#S#...#S#",
#    "###################",
#    "",
#    "#########################",
#    "#@..#.#@....#@..#.#@....#",
#    "#.###.#.#####.#.#.#####.#",
#    "#.....#.#...#.#.#.#.#...#",
#    "#####.#.#.###.###.#.#.###",
#    "#....S#....S#....S#....S#",
#    "#########################",
#    "",
#    "#########################",
#    "#@..#...#@....#.#@......#",
#    "#.#.#.#.#.#####.#.#.#####",
#    "#.#...#.#.#.....#.#.....#",
#    "#.#######.#.###.#.#####.#",
#    "#...#...#.#...#.#.#...#.#",
#    "#.#.#.###.###.#.#.###.#.#",
#    "#.#....S#.....#S#...#..S#",
#    "#########################"
#]

#if show_input_con:
#    for line in input:
#        print(line)

mazes: list[list[str]] = []
started: bool = False

current_maze_set: list[str] = []

for line in input:

    if line.count("#") == len(line) and len(line) > 1:
        if started:
            if len(current_maze_set) > 1:
                current_maze_set.append(line)
                mazes.append([maze_line for maze_line in current_maze_set])
                current_maze_set = []
        started = not started

    if started:
        current_maze_set.append(line)

mazes_solutions: int = 1

for maze_set in mazes:
    mazes_solution: int = 0

    new_maze_set = replace_mazes(maze_set)

    robots: list[list[int]] = get_robot_locations(new_maze_set)
    for robot in robots:
        solution: list[str] = search(new_maze_set, robot)
        mazes_solution += len(solution)

    mazes_solutions *= mazes_solution

print(mazes_solutions)
