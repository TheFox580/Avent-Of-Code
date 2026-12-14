import os

from .exceptions import InputNotFoundException

def show_input() -> None:

    file_path: str = os.curdir[:-1] + "input.txt"
    input: list[str] = []

    if not os.path.exists(file_path):
        raise InputNotFoundException()

    with open(file_path, "r") as file:
        input = file.readlines()
        file.close()

    for i in range(len(input)):
        input[i] = input[i].removesuffix("\n")

    for line in input:
        print(line)
