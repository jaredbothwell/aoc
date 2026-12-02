from collections import Counter
import math

def sort_ids_by_freq(ids: list[int]) -> list[int] : 
    return [item for item, _ in Counter(ids).most_common()]


def part1(ids: list[int]) -> int:
    return math.prod(ids[:3])


def part2(ids: list[int]) -> int:
    return math.prod(ids[-3:])


def parse_input(input_data: str) -> list[int]:
    return [int(x) for x in input_data.splitlines()]


def solve(input_data: str) -> tuple[int, int]:
    parsed_data = parse_input(input_data)
    sorted_ids = sort_ids_by_freq(parsed_data)
    return part1(sorted_ids), part2(sorted_ids)
