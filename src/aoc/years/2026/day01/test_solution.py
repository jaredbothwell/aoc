from aoc.utils.testing import test_solve

from .solution import solve

test_input: list[tuple[str, int, int]] = [
    (
        """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""",
        186276,
        193050,
    )
]


def test_solution():
    test_solve(solve, test_input)
