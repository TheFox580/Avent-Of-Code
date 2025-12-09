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

    for id in range(startID, endID+1):
        strID = str(id)
        l = len(strID)
        for i in range(l//2):
            if not l % (i+1):
                subStr = strID[:i+1]
                for j in range(i+1,l-i+1,i+1):
                    if subStr != strID[j:j+i+1]:
                        break
                    elif j == l-i-1:
                        invalidIDsAddedUp += id
                        break
                

print(invalidIDsAddedUp)