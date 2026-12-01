import requests, os
from dotenv import load_dotenv

def get_token() -> str:
    load_dotenv()

    token = os.getenv("TOKEN")
    if type(token) == str:
        return token
    return ""


def get_input(year: int, day: int) -> tuple[bool, list[str] | str]:

    req = requests.get(f"https://adventofcode.com/{year}/day/{day}/input", headers={
        "Cookie": get_token()
    })
    if req.ok:
        input = req.text.split("\n")
        input.pop()
        return (req.ok, input)
    return (req.ok, "Session token is incorrect, make sure to get a working one.")

input = get_input(2026, 1)

if input[0]:
    print(input[1])
else:
    print(input[0])
