from collections import Counter


def part1(parsed_data: str) -> int:
    c = Counter(parsed_data)
    return c["("] - c[")"]


def part2(parsed_data: str) -> int:
    floor = 0
    for i, c in enumerate(parsed_data):
        floor += 1 if c == "(" else -1
        if floor < 0:
            return i + 1
    return -1


def parse_input(input_data: str) -> str:
    return input_data.strip()


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
