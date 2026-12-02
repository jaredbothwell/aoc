def part1(colors: str) -> int:
    pattern = "roygbv" * 2
    distance = 0
    curr = "r"
    for c in colors:
        i = pattern.index(curr)+1
        distance += pattern[i:i+6].index(c) + 1
        curr = c
    return distance


def part2(colors: str) -> int:
    order = "rvbgyo"
    sorted_colors = sorted(colors, key=lambda x: (order.index(x), x))
    return part1(''.join(sorted_colors))


def parse_input(input_data: str) -> str:
    return list(input_data.strip());


def solve(input_data: str) -> tuple[int, int]:
    parsed_data = parse_input(input_data)
    return part1(parsed_data), part2(parsed_data)
