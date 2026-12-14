from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

def parse_info(line_of_info: str) -> None:
    info_split: list[str] = line_of_info.split(" ")
    marker: str = info_split[0]

    if "at" in info_split:
        loc: str = info_split[3]

        infos[marker] = f"at {loc}"

    elif "between" in info_split:
        between_1: str = info_split[3]
        between_2: str = info_split[5]

        infos[marker] = f"between {between_1},{between_2}"

    else:
        relative: str = info_split[2]
        relative_to: str = info_split[4]

        infos[marker] = f"relative {relative_to}|{relative}"

def get_loc(marker: str) -> str:
    info: str = infos[marker]

    info_split: list[str] = info.split(" ")

    if info_split[0] == "between":
        markers: list[str] = info_split[1].split(",")
        loc_1: list[str] = get_loc(markers[0]).split(",")
        loc_2: list[str] = get_loc(markers[1]).split(",")

        new_loc: str = f"{round((int(loc_1[0])+int(loc_2[0]))/2)},{round((int(loc_1[1])+int(loc_2[1]))/2)}"

        return new_loc

    elif info_split[0] == "at":
        return info_split[1]

    elif info_split[0] == "relative":
        relative_info: list[str] = info_split[1].split("|")
        relative_to: list[str] = get_loc(relative_info[0]).split(",")
        relative_loc: list[str] = relative_info[1].split(",")

        new_loc = f"{int(relative_to[0])+int(relative_loc[0])},{int(relative_to[1])+int(relative_loc[1])}"

        return new_loc

    return ""

input: list[str] = get_input(2026, 7)
show_input_con: bool = False

if show_input_con:
    show_input()

infos: dict[str, str] = {}

for line in input:
    parse_info(line)

loc: str = get_loc("SHOVEL")

print(loc)
