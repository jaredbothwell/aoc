import re


def ints(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"-?\d+", text)]


def is_integer(s):
    try:
        int(s)
        return True
    except ValueError:
        return False
