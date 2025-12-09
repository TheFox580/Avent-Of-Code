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
toAdd = 1

while toAdd > 0:
    toAdd = 0
    
    new_grid = [["." for x in range(len(grid[0]))] for y in range(len(grid))]
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            new_grid[y][x] = grid[y][x]

    for line in range(len(grid)):
        for col in range(len(grid[line])):
            if toiletPapersAround(line, col) < 4:
                new_grid[line][col] = "."
                toAdd += 1

    toiletPapersAcessible += toAdd

    grid = new_grid
                

print(toiletPapersAcessible)