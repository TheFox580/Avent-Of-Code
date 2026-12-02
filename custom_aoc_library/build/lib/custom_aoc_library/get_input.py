import urllib3

from .exeptions import *
from .auth import get_token

def get_input(year: int, day: int) -> list[str]:

    if year < 2015 or year > 2026:
        raise InputNotAvailableException()

    max = 25

    if year > 2025:
        max = 12

    if day < 1 or day > max:
        raise InputNotAvailableException()


    req = urllib3.request("GET", f"https://adventofcode.com/{year}/day/{day}/input", headers={
        "Cookie": f"session={get_token()}"
    })

    if req.status != 200:
        if req.status == 400:
            raise InvalidTokenException()
        elif req.status == 404:
            raise InputNotAvailableException()
    input = req.data.decode().split("\n")
    input.pop()
    return input
