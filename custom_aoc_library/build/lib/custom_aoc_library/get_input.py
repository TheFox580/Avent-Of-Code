import requests, os
from dotenv import load_dotenv

class InvalidTokenException(Exception):
    def __init__(self):
        super().__init__("Your AOC Token is invalid.")

def get_token() -> str:
    load_dotenv()

    token = os.getenv("TOKEN")
    if type(token) == str:
        return token
    return ""


def get_input(year: int, day: int) -> list[str]:

    req = requests.get(f"https://adventofcode.com/{year}/day/{day}/input", headers={
        "Cookie": get_token()
    })

    if not req.ok:
        raise InvalidTokenException()
    input = req.text.split("\n")
    input.pop()
    return input

if __name__ == "__main__":
    input = get_input(2026, 1)
    print(input)
