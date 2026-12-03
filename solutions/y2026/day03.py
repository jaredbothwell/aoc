def part1(grid: list[str]) -> int:
    width = len(grid[0])
    height = len(grid)

    count = 0
    for y in range(0, height - 1):
        for x in range(0, width - 1):
            if grid[y][x] != "#":
                continue

            for size in range(1, min(height - y, width - x)):
                if (
                    grid[y + size][x + size] == "#"
                    and grid[y + size][x] == "#"
                    and grid[y][x + size] == "#"
                ):
                    count += 1

    return count


def part2(grid: list[str]) -> int:
    width = len(grid[0])
    height = len(grid)
    trees: list[tuple[int, int]] = []
    count = 0
    for y in range(0, height):
        for x in range(0, width):
            if grid[y][x] == "#":
                trees.append((x, y))

    for x1, y1 in trees:
        for x2, y2 in trees:
            if x2 < x1 or y2 < y1:
                continue

            dy = y2 - y1
            dx = x2 - x1

            if dx == 0:
                continue

            x3 = x1 + dy
            y3 = y1 - dx

            x4 = x2 + dy
            y4 = y2 - dx

            if (
                x3 < 0
                or x3 >= width
                or x4 < 0
                or x4 >= width
                or y3 < 0
                or y3 >= height
                or y4 < 0
                or y4 >= height
            ):
                continue

            if grid[y3][x3] == "#" and grid[y4][x4] == "#":
                count += 1

    return count


def parse_input(input_data: str) -> list[str]:
    return input_data.splitlines()


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
