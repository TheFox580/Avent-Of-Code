from custom_aoc_library.get_input import get_input
from custom_aoc_library.submit import submit

input: list[str] = get_input(2026, 1)
show_input: bool = False

if show_input:
    print(f"Input: {input}")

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

success = submit(
    year=2026,
    day=1,
    part=1,
    answer=mult
)

print(success)
