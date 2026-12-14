from custom_aoc_library.get_input import get_input
from custom_aoc_library.show_input import show_input

def createPattern(list_inst: list[str], size: int) -> list[str]:
    patterns: list[str] = []

    if size <= 1:
        for inst in list_inst:
            patterns.append(inst)
    else:
        last_patterns: list[str] = createPattern(list_inst, size-1)
        for pattern in last_patterns:
            for inst in list_inst:
                patterns.append(pattern+inst)

    return patterns

input: list[str] = get_input(2026, 4)
show_input_con: bool = False

if show_input_con:
    show_input()

instruction: list[str] = ['r', 'o', 'y', 'g', 'b', 'v']
unknown: str = '?'

total_instruction = 0

for barcode in input:
    diff_instruction: list[str] = []
    for letter in barcode:
        if letter != unknown and letter not in diff_instruction:
            diff_instruction.append(letter)

    inst_amount: int = len(diff_instruction)
    if inst_amount < 2:
        total_instruction += 1
        continue

    match = False
    for i in range(len(barcode)):

        if not match:
            patterns: list[str] = createPattern(diff_instruction, i)

            for pattern in patterns:

                fake_barcode: str = ""
                j: int = 0
                while len(fake_barcode) < len(barcode):
                    fake_barcode += pattern[j]
                    j += 1
                    j %= len(pattern)

                correct = True
                for j in range(len(fake_barcode)):
                    if barcode[j] == unknown:
                        continue
                    if barcode[j] == fake_barcode[j]:
                        continue
                    correct = False
                    break

                if correct:
                    #print(f"{fake_barcode} matches {barcode} | Pattern: {pattern}")
                    total_instruction += len(pattern)
                    diff_instruction = [inst for inst in pattern]
                    match = True
                    break

    if not match:
        #print(f"Nothing matches {barcode}")
        total_instruction += len(barcode)

    #print(f"barcode {barcode} has {len(diff_instruction)} different instruction(s)")

print(f"{total_instruction} instructions need to be printed")
