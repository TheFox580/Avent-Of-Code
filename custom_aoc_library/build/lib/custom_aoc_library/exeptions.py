class InvalidTokenException(Exception):
    def __init__(self):
        super().__init__("Your AOC Token is invalid.")

class InputNotAvailableException(Exception):
    def __init__(self):
        super().__init__("This input is not available.")
