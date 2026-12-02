import pytest

from aoc.runner import format_duration, format_table


@pytest.mark.parametrize(
    ("seconds", "expected"),
    [
        (0.0000004, "0µs"),
        (0.000042, "42µs"),
        (0.0123, "12.3ms"),
        (0.09, "90.0ms"),
        (2.5, "2.50s"),
        (75.04, "1m 15.0s"),
    ],
)
def test_format_duration(seconds: float, expected: str):
    assert format_duration(seconds) == expected


def test_format_table_aligns_columns():
    table = format_table(
        [
            ("Parse", "", "12µs"),
            ("Part 1", "609261609", "1.50s"),
            ("Total", "", "1.50s"),
        ]
    )
    widths = {len(line) for line in table.splitlines()}
    assert len(widths) == 1
    assert "│ Part 1 │ 609261609 │ 1.50s │" in table
