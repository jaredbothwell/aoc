from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

from aoc.utils.ints import ints
from aoc.utils.point import Point

type ParsedInput = list[Instruction]
type Grid = list[list[int]]

GRID_SIZE = 1000


class Action(Enum):
    TURN_ON = "on"
    TURN_OFF = "off"
    TOGGLE = "toggle"


@dataclass(frozen=True)
class Instruction:
    action: Action
    start: Point
    end: Point


def update1(action: Action, cell: int) -> int:
    match action:
        case Action.TURN_OFF:
            return False
        case Action.TURN_ON:
            return True
        case Action.TOGGLE:
            return not cell


def update2(action: Action, cell: int) -> int:
    match action:
        case Action.TURN_OFF:
            return max(cell - 1, 0)
        case Action.TURN_ON:
            return cell + 1
        case Action.TOGGLE:
            return cell + 2


def helper(
    instructions: list[Instruction],
    update: Callable[[Action, int], int],
):
    grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
    for i in instructions:
        columns = slice(i.start.x, i.end.x + 1)
        for row in grid[i.start.y : i.end.y + 1]:
            row[columns] = map(lambda cell: update(i.action, cell), row[columns])
    return sum(map(sum, grid))


def part1(instructions: ParsedInput) -> int:
    return helper(instructions, update1)


def part2(instructions: ParsedInput) -> int:
    return helper(instructions, update2)


def parse_instruction(line: str) -> Instruction:
    *_, action, start, _, end = line.split()
    return Instruction(Action(action), Point(*ints(start)), Point(*ints(end)))


def parse_input(input_data: str) -> ParsedInput:
    return [parse_instruction(line) for line in input_data.splitlines()]


def solve(input_data: str) -> tuple[int, int]:
    parsed_input = parse_input(input_data)
    return part1(parsed_input), part2(parsed_input)
