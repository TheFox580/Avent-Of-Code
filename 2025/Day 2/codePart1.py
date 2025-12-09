ranges = []

with open('./2025/Day 2/input.txt', "r") as file:
    idRange = []
    Id = ""
    for line in file:
        for letter in line:
            if letter == ",":
                idRange.append(int(Id))
                Id = ""
                ranges.append(idRange)
                idRange = []
            elif letter == "-":
                idRange.append(int(Id))
                Id = ""
            else:
                Id += letter
    idRange.append(int(Id))
    ranges.append(idRange)

invalidIDsAddedUp = 0

for idRange in ranges:
    startID = idRange[0]
    endID = idRange[1]

    nbIDs = endID - startID + 1

    for idDiff in range(nbIDs):
        currentID = str(startID + idDiff)
        if len(currentID) > 1:
            halfIndex = (len(currentID) // 2)
            pattern = currentID[:-halfIndex]
            if len(currentID)%2:
                halfIndex += 1
            if pattern == currentID[halfIndex:]:
                invalidIDsAddedUp += int(currentID)
                

print(invalidIDsAddedUp)