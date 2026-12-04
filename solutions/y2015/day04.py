import hashlib

type ParsedInput = str


def min_hash(text: str, n: int) -> int:
    for i in range(10000000):
        combined = text + str(i)
        md5_hash = hashlib.md5(combined.encode("utf-8")).hexdigest()
        if md5_hash[:n] == "0" * n:
            return i
    return 0


def part1(text: ParsedInput) -> int:
    return min_hash(text, 5)


def part2(text: ParsedInput) -> int:
    return min_hash(text, 6)


def parse_input(input_data: str) -> ParsedInput:
    return input_data.strip()


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
