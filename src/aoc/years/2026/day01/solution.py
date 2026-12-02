from collections import Counter
from functools import reduce

def sort_ids_by_freq(ids: list[int]) -> list[int] : 
    return [item for item, _ in Counter(ids).most_common()]


def prod(nums: list[int]):
    return reduce(lambda a, b: a*b, nums)


def part1(ids: list[int]) -> int:
    sorted_ids = sort_ids_by_freq(ids)
    return prod(sorted_ids[:3])


def part2(ids: list[int]) -> int:
    sorted_ids = sort_ids_by_freq(ids)
    return prod(sorted_ids[-3:])


def parse_input(input_data: str) -> list[int]:
    return [int(x) for x in input_data.splitlines()]


def solve(input_data: str) -> tuple[int, int]:
    parsed_data = parse_input(input_data)
    return part1(parsed_data), part2(parsed_data)
