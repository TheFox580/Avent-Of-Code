joltageRatings = []

with open('./2025/Day 3/input.txt', "r") as file:
    for line in file:
        joltageRatings.append(line[:-1])

total = 0

class Pile:

    def __init__(self):
        self.__content = []

    def __len__(self):
        return len(self.__content)
    
    def __str__(self):
        return str(self.__content)
    
    def __repr__(self):
        return self.__str__()
    
    def __int__(self):
        string = ""
        for char in self.__content:
            string += char

        return int(string)
    
    def isEmpty(self):
        return len(self.__content) == 0

    def append(self, elm):
        self.__content.append(elm)

    def remove(self):
        return self.__content.pop()
    
    def top(self):
        return self.__content[-1]

def getJoltage(joltageRating):
    pile = Pile()
    while len(joltageRating) > 0:

        joltage = joltageRating[0]
        if pile.isEmpty():
            pile.append(joltage)
        
        else:
            while not pile.isEmpty() and int(joltage) > int(pile.top()) and (len(pile) + len(joltageRating)) > 12:
                pile.remove()
            if len(pile) < 12:
                pile.append(joltage)
        
        joltageRating = joltageRating[1:]
    return int(pile)


for joltageRating in joltageRatings:
    joltage = getJoltage(joltageRating)
    print(joltage)
    total += joltage



print(f"Total : {total}")