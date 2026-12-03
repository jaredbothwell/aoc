import re


def ints(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"-?\d+", text)]
