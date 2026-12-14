from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

input: list[str] = get_input(2026, 1)
show_input_con: bool = False

if show_input_con:
    show_input()

id_count: dict[str, int] = {}

for id in input:
    if id in id_count:
        id_count[id] = id_count[id] + 1
    else:
        id_count[id] = 1

id_amount: int = len(id_count)
ids_sorted: list[str] = []

count: int = 1
while (id_amount > 0):
    for id in id_count.keys():
        if id_count[id] == count:
            ids_sorted.insert(0, id)
            id_amount -= 1
    count += 1

mult: int = 1

for i in range(3):
    mult *= int(ids_sorted[i])

print(f"Answer: {mult}")
