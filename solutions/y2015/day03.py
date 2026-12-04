from aoc.utils.point import Direction, Point

type ParsedInput = list[Direction]


def deliver_gifts(movers: list[Point], directions: ParsedInput) -> int:
    visited: set[Point] = {movers[0]}
    for i, d in enumerate(directions):
        turn = i % len(movers)
        movers[turn] = movers[turn].move(d)
        visited.add(movers[turn])
    return len(visited)


def part1(directions: ParsedInput) -> int:
    santa = Point(0, 0)
    return deliver_gifts([santa], directions)


def part2(directions: ParsedInput) -> int:
    santa = Point(0, 0)
    robo = Point(0, 0)
    return deliver_gifts([santa, robo], directions)


def parse_input(input_data: str) -> ParsedInput:
    return [parse_direction(c) for c in input_data.strip()]


def parse_direction(c: str) -> Direction:
    match c:
        case "^":
            return Direction.UP
        case "v":
            return Direction.DOWN
        case "<":
            return Direction.LEFT
        case ">":
            return Direction.RIGHT
        case _:
            raise ValueError


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
