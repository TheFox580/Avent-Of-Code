grid = []

with open('./2025/Day 4/input.txt', "r") as file:
    for line in file:
        gridLine = []
        for elm in line:
            if elm != '\n':
                gridLine.append(elm)
        grid.append(gridLine)

def toiletPapersAround(line, col):
    if grid[line][col] != "@":
        return 4
    count = 0

    if line > 0:
        count += grid[line-1][col] == "@"
        if col > 0:
            count += grid[line-1][col-1] == "@"
        if col < len(grid[0]) - 1:
            count += grid[line-1][col+1] == "@"

    if line < len(grid)-1:
        count += grid[line+1][col] == "@"
        if col > 0:
            count += grid[line+1][col-1] == "@"
        if col < len(grid[0]) - 1:
            count += grid[line+1][col+1] == "@"

    if col > 0:
        count += grid[line][col-1] == "@"

    if col < len(grid[0]) - 1:
        count += grid[line][col+1] == "@"

    return count

toiletPapersAcessible = 0

for line in range(len(grid)):
    for col in range(len(grid[line])):
        toiletPapersAcessible += toiletPapersAround(line, col) < 4

print(toiletPapersAcessible)