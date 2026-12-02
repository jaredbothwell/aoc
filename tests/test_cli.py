import pytest

from aoc.cli import build_parser


def test_submit_requires_part():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["submit"])


def test_day_must_be_in_range():
    with pytest.raises(SystemExit):
        build_parser().parse_args(["run", "-d", "26"])


def test_run_parses_part():
    args = build_parser().parse_args(["run", "-y", "2025", "-d", "3", "-p", "2"])
    assert (args.year, args.day, args.part) == (2025, 3, 2)
