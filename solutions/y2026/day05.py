import math
from collections import deque
from dataclasses import dataclass
from enum import Enum
from itertools import product

type ParsedInput = list[Button]


@dataclass(frozen=True)
class Append:
    value: int


@dataclass(frozen=True)
class Multiply:
    value: int


@dataclass(frozen=True)
class Divide:
    value: int


@dataclass(frozen=True)
class Replace:
    a: int
    b: int


class Literal(Enum):
    OCT = "oct"
    BKSP = "bksp"


type Button = Append | Multiply | Divide | Replace | Literal


def part1(buttons: ParsedInput) -> int:
    seen = {0}
    for perm in list(product(buttons, repeat=3)):
        curr: int = 0
        for button in perm:
            curr = press_button(curr, button)
            seen.add(curr)
    return sum(seen)


def part2(buttons: ParsedInput) -> int:
    q = deque([0])
    seen = {0}
    while q:
        curr = q.popleft()
        for button in buttons:
            result = press_button(curr, button)
            if len(str(result)) > 4:
                continue
            if result not in seen:
                q.append(result)
            seen.add(result)
    return sum(seen)


def press_button(curr: int, button: Button) -> int:
    match button:
        case Append(x):
            return int(x) if curr == 0 else int(str(curr) + str(x))
        case Multiply(x):
            return curr * x
        case Divide(x):
            return math.floor(curr / x)
        case Replace(x, y):
            return int(str(curr).replace(str(x), str(y)))
        case Literal.OCT:
            return int(f"{curr:o}")
        case Literal.BKSP:
            s = str(curr)
            return 0 if len(s) == 1 else int(s[:-1])


def tokenize(raw: str) -> list[str]:
    trimmed = raw.strip("[]")
    tokens = (
        trimmed.replace("*", " * ").replace("/", " / ").replace("->", " -> ").split()
    )
    return tokens


def parse_button(raw: str) -> Button:
    match tokenize(raw):
        case ["oct"]:
            return Literal.OCT
        case ["bksp"]:
            return Literal.BKSP
        case [x]:
            if not x.isdigit():
                raise ValueError
            return Append(int(x))
        case ["*", x]:
            if not x.isdigit():
                raise ValueError
            return Multiply(int(x))
        case ["/", x]:
            if not x.isdigit():
                raise ValueError
            return Divide(int(x))
        case [x, "->", y]:
            if not x.isdigit() or not y.isdigit():
                raise ValueError
            return Replace(int(x), int(y))
        case _:
            raise ValueError


def parse_input(input_data: str) -> ParsedInput:
    return [parse_button(group) for group in input_data.split(" ")]


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
