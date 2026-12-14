import urllib3, os

from .exceptions import InputNotAvailableException, InvalidTokenException
from .auth import get_token

def get_input(year: int, day: int) -> list[str]:

    file_path: str = os.curdir[:-1] + "input.txt"

    if os.path.exists(file_path):
        input = ""

        with open(file_path, "r") as file:
            input = file.readlines()
            file.close()

        for i in range(len(input)):
            input[i] = input[i].removesuffix("\n")

        return input


    if year < 2015 or year > 2026:
        raise InputNotAvailableException()

    max = 25

    if year > 2025:
        max = 12

    if day < 1 or day > max:
        raise InputNotAvailableException()

    pool_manager: urllib3.PoolManager = urllib3.PoolManager()

    res = pool_manager.request_encode_body(
        method="GET",
        url=f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={get_token()}"},
        encode_multipart=False
    )

    if res.status != 200:
        if res.status == 400:
            raise InvalidTokenException()
        else:
            raise InputNotAvailableException()
    input = res.data.decode()

    with open(file_path, "w") as file:
        file.writelines(input)

    input = input.split("\n")
    input.pop()

    return input
