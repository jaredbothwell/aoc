def part1(grid: list[str]) -> int:
    height = len(grid)
    count = 0
    for y in range(height - 1):
        top_tree_xs = [x for x, c in enumerate(grid[y]) if c == "#"]
        max_size = height - 1 - y

        for i, x1 in enumerate(top_tree_xs):
            for x2 in top_tree_xs[i + 1 :]:
                size = x2 - x1
                if size > max_size:
                    break

                bottom_row = grid[y + size]
                if bottom_row[x1] == "#" and bottom_row[x2] == "#":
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

    for i, (x1, y1) in enumerate(trees):
        for x2, y2 in trees[i + 1 :]:
            if x2 <= x1:
                continue

            dx, dy = x2 - x1, y2 - y1
            x3, y3 = x1 + dy, y1 - dx
            x4, y4 = x2 + dy, y2 - dx

            if x4 < width and y3 >= 0 and grid[y3][x3] == "#" and grid[y4][x4] == "#":
                count += 1

    return count


def parse_input(input_data: str) -> list[str]:
    return input_data.splitlines()


def solve(input_data: str) -> tuple[int, int]:
    return part1(parse_input(input_data)), part2(parse_input(input_data))
