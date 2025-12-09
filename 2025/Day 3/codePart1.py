joltageRatings = []

with open('./2025/Day 3/input.txt', "r") as file:
    for line in file:
        joltageRatings.append(line[:-1])

total = 0

for joltageRating in joltageRatings:
    biggest = 0
    for start in range(len(joltageRating)-1):
        for end in range(start+1, len(joltageRating)):
            currentJoltage = int(joltageRating[start]+joltageRating[end])
            if biggest < currentJoltage:
                biggest = currentJoltage
    total += biggest

print(f"Total : {total}")