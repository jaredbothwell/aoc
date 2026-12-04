type ParsedInput = list[str]


VOWELS = "aieou"
BAD = {"ab", "cd", "pq", "xy"}


def is_nice_1(word: str) -> bool:
    vowel_count = sum(1 if c in VOWELS else 0 for c in word)
    if vowel_count < 3:
        return False
    has_double = False
    for i in range(len(word) - 1):
        pair = word[i : i + 2]
        if pair in BAD:
            return False
        a, b = pair
        if a == b:
            has_double = True
    return has_double


def is_nice_2(word: str) -> bool:
    if len(word) < 4:
        return False

    has_double_pair = False
    seen = {}
    for i in range(0, len(word) - 1):
        pair = word[i : i + 2]
        if pair not in seen:
            seen[pair] = i
        elif i > seen[pair] + 1:
            has_double_pair = True

    if not has_double_pair:
        return False

    has_matching_pair = False
    for i in range(1, len(word) - 1):
        if word[i - 1] == word[i + 1]:
            has_matching_pair = True

    return has_matching_pair


def part1(lines: ParsedInput) -> int:
    return sum(is_nice_1(line) for line in lines)


def part2(lines: ParsedInput) -> int:
    return sum(is_nice_2(line) for line in lines)


def parse_input(input_data: str) -> ParsedInput:
    return input_data.splitlines()


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
