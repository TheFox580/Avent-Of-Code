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



    pool_manager = urllib3.PoolManager()

    res = pool_manager.request_encode_body(
        method="POST",
        url=f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={get_token()}"},
        encode_multipart=False
    )

    if res.status != 200:
        if res.status == 400:
            raise InvalidTokenException()
        else:
            raise InputNotAvailableException()
    input = res.data.decode().split("\n")
    input.pop()
    return input
