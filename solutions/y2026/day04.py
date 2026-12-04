def find_pattern(barcode: str) -> int:
    known = [(i, c) for i, c in enumerate(barcode) if c != "?"]
    if len(known) <= 1:
        return 1

    for size in range(1, len(barcode)):
        pattern = {}
        valid = True
        for i, c in known:
            j = i % size
            if j in pattern and pattern[j] != c:
                valid = False
                break
            pattern[j] = c
        if valid:
            return size

    return len(barcode)


def part1(lines: list[str]) -> int:
    count = 0
    for line in lines:
        count += find_pattern(line)
    return count


def part2(barcode: str) -> int:
    return find_pattern(barcode)


def parse_input_1(input_data: str) -> list[str]:
    return input_data.splitlines()


def parse_input_2(input_data: str) -> str:
    return input_data.replace("\n", "")


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input_1(input_data)), part2(parse_input_2(input_data))
