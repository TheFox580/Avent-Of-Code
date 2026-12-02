import urllib3
from urllib3.exceptions import HTTPError

from .exeptions import *
from .auth import get_token

def submit(year: int, day: int, part: int, answer: int) -> bool:

    if year < 2015 or year > 2026:
        raise InputNotAvailableException()

    max = 25

    if year > 2025:
        max = 12

    if day < 1 or day > max:
        raise InputNotAvailableException()

    token = get_token()

    pool_manager = urllib3.PoolManager()

    res = pool_manager.request_encode_body(
        method="POST",
        url=f"https://adventofcode.com/{year}/day/{day}/answer",
        fields={"level": f"{part}", "answer":f"{answer}"},
        headers={"Cookie": f"session={get_token()}"},
        encode_multipart=False
    )

    if res.status != 200:
        raise HTTPError(f"HTTP Error | {res.status}")

    data = res.data.decode()
    if "[Log In]" in data:
        raise InvalidTokenException()

    return not "That's not the right answer" in data
