import math
from itertools import product

colors = "roygbv"


def find_pattern(line: str) -> int:
    for size in range(1, len(line) + 1):
        choices = [colors if c == "?" else c for c in line[:size]]
        patterns = ["".join(combo) for combo in product(*choices)]
        for p in patterns:
            test = p * math.ceil(len(line) / len(p))
            if all(x == "?" or x == test[j] for j, x in enumerate(line)):
                return len(p)
    return -1


def part1(lines: list[str]) -> int:
    count = 0
    for line in lines:
        count += find_pattern(line)
    return count


def part2(barcode: str) -> int:
    for size in range(1, len(barcode) + 1):
        pattern = ["?"] * size
        valid = True
        for i, c in enumerate(barcode):
            if pattern[i % size] != "?" and c != "?" and c != pattern[i % size]:
                valid = False
                break
            else:
                pattern[i % size] = c

        if valid:
            return size

    return -1


def parse_input_1(input_data: str) -> list[str]:
    return input_data.splitlines()


def parse_input_2(input_data: str) -> str:
    return input_data.replace("\n", "")


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input_1(input_data)), part2(parse_input_2(input_data))
