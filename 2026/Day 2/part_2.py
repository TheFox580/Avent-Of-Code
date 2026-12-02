from custom_aoc_library.get_input import get_input
from custom_aoc_library.submit import submit

input: list[str] = get_input(2026, 2)
show_input: bool = False

if show_input:
    print(f"Input: {input}")

cycle: list[str] = ['r', 'o', 'y', 'g', 'b', 'v']
cycle_index: int = 0

better_input: list[str] = []

for i in range(len(cycle)):
    current_waypoint: str = cycle[(len(cycle) - i) % len(cycle)]
    for waypoint_to_visit in input[0]:
        if waypoint_to_visit == current_waypoint:
            better_input.append(waypoint_to_visit)

distance_travelled: int = 0

for waypoint_to_visit in better_input:
    distance_travelled += 1
    cycle_index += 1
    if cycle_index >= len(cycle):
        cycle_index = 0
    current_waypoint = cycle[cycle_index]
    while (current_waypoint != waypoint_to_visit):
        distance_travelled += 1
        cycle_index += 1
        if cycle_index >= len(cycle):
            cycle_index = 0
        current_waypoint = cycle[cycle_index]

print(distance_travelled)

#success = submit(
#    year=2026,
#    day=2,
#    part=1,
#    answer=0
#)
#
#print(success)
