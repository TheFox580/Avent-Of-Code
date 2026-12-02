import os
from dotenv import load_dotenv

def get_token() -> str:
    load_dotenv()

    token = os.getenv("TOKEN")
    if type(token) == str:
        return token
    return ""
