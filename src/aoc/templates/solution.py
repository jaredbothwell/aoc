type Parsed = str


def part1(parsed_data: Parsed) -> int:
    raise NotImplementedError


def part2(parsed_data: Parsed) -> int:
    raise NotImplementedError


def parse_input(input_data: str) -> Parsed:
    return input_data.strip()


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
