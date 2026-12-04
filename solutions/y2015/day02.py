from aoc.utils.ints import ints

type Parsed = list[tuple[int, int, int]]


def part1(presents: Parsed) -> int:
    total = 0
    for l, w, h in presents:  # noqa: E741
        s1, s2, s3 = l * w, w * h, h * l
        a = 2 * s1 + 2 * s2 + 2 * s3
        s = min(s1, s2, s3)
        total += a + s
    return total


def part2(presents: Parsed) -> int:
    total = 0
    for l, w, h in presents:  # noqa: E741
        min_perimeter = 2 * (l + w + h - max(l, w, h))
        total += min_perimeter + l * w * h
    return total


def parse_input(input_data: str) -> Parsed:
    lines = input_data.splitlines()
    result: list[tuple[int, int, int]] = []
    for line in lines:
        vals = ints(line)
        result.append((vals[0], vals[1], vals[2]))
    return result


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
