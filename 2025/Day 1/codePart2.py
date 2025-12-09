lines = []

start = 50
nb0 = 0

with open('./2025/Day 1/input.txt', "r") as file:
    for line in file:
        lines.append(line)

for line in lines:
    move = int(line[1:])
    if line[0] == "L":
        for _ in range(move):
            start -= 1
            nb0 += start == 0
            if start < 0:
                start = 99
    else:
        for _ in range(move):
            start += 1
            if start > 99:
                start = 0
            nb0 += start == 0

print(nb0)