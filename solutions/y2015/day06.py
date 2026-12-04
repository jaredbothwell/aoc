from dataclasses import dataclass
from enum import Enum

from aoc.utils.ints import ints
from aoc.utils.point import Point

type ParsedInput = list[Instruction]


def part1(instructions: ParsedInput) -> int:
    grid: list[list[bool]] = [[False for _ in range(1000)] for _ in range(1000)]
    for i in instructions:
        for y in range(i.start.y, i.end.y + 1):
            for x in range(i.start.x, i.end.x + 1):
                match i.action:
                    case Action.TURN_OFF:
                        grid[y][x] = False
                    case Action.TURN_ON:
                        grid[y][x] = True
                    case Action.TOGGLE:
                        grid[y][x] = not grid[y][x]

    return sum(sum(row) for row in grid)


def part2(instructions: ParsedInput) -> int:
    grid: list[list[int]] = [[0 for _ in range(1000)] for _ in range(1000)]
    for i in instructions:
        for y in range(i.start.y, i.end.y + 1):
            for x in range(i.start.x, i.end.x + 1):
                match i.action:
                    case Action.TURN_OFF:
                        grid[y][x] = max(grid[y][x] - 1, 0)
                    case Action.TURN_ON:
                        grid[y][x] += 1
                    case Action.TOGGLE:
                        grid[y][x] += 2

    return sum(sum(row) for row in grid)


def parse_input(input_data: str) -> ParsedInput:
    lines = input_data.splitlines()
    instructions: ParsedInput = []
    for line in lines:
        groups = line.split(" ")

        curr = groups.pop(0)
        if curr == "turn":
            curr = groups.pop(0)

        x1, y1 = ints(groups[-3])
        x2, y2 = ints(groups[-1])
        p1 = Point(x1, y1)
        p2 = Point(x2, y2)

        instructions.append(Instruction(action=parse_action(curr), start=p1, end=p2))
    return instructions


class Action(Enum):
    TURN_ON = 1
    TURN_OFF = 2
    TOGGLE = 3


def parse_action(raw: str) -> Action:
    match raw:
        case "on":
            return Action.TURN_ON
        case "off":
            return Action.TURN_OFF
        case "toggle":
            return Action.TOGGLE
        case _:
            raise ValueError


@dataclass
class Instruction:
    action: Action
    start: Point
    end: Point

    def __str__(self) -> str:
        return f"{self.action} {self.start}-{self.end}"


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
