import requests, os
from dotenv import load_dotenv

class InvalidTokenException(Exception):
    def __init__(self):
        super().__init__("Your AOC Token is invalid.")

class InputNotAvailableException(Exception):
    def __init__(self):
        super().__init__("This input is not available.")

def get_token() -> str:
    load_dotenv()

    token = os.getenv("TOKEN")
    if type(token) == str:
        return token
    return ""


def get_input(year: int, day: int) -> list[str]:

    if year < 2015 or year > 2026:
        raise InputNotAvailableException()

    max = 25

    if year > 2025:
        max = 12

    if day < 1 or day > max:
        raise InputNotAvailableException()


    req = requests.get(f"https://adventofcode.com/{year}/day/{day}/input", headers={
        "Cookie": get_token()
    })

    if not req.ok:
        if req.status_code == 400:
            raise InvalidTokenException()
        elif req.status_code == 404:
            raise InputNotAvailableException()
    input = req.text.split("\n")
    input.pop()
    return input

if __name__ == "__main__":
    input = get_input(2025, 16)
    print(input)
