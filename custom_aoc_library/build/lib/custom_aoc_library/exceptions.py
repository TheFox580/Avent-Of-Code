class InvalidTokenException(Exception):
    def __init__(self):
        super().__init__("Your AOC Token is invalid.")

class InputNotAvailableException(Exception):
    def __init__(self):
        super().__init__("This input is not available.")

class InputNotFoundException(Exception):
    def __init__(self):
        super().__init__("No 'input.txt' have been found, please run `get_input()` or maunally create an 'input.txt'")
