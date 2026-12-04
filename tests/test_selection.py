from pathlib import Path

import pytest

from aoc import cli, paths
from aoc.selection import Selection, load_selection

Calls = list[tuple[str, int, int]]


@pytest.fixture
def commands(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Calls:
    calls: Calls = []
    (tmp_path / "y2015").mkdir()
    (tmp_path / "y2015" / "day05.py").touch()
    monkeypatch.setattr(paths, "SOLUTIONS_DIR", tmp_path)
    monkeypatch.setattr(paths, "SELECTION_PATH", tmp_path / ".aoc-puzzle")
    monkeypatch.setattr(
        cli, "run_solution", lambda year, day, _part: calls.append(("run", year, day))
    )
    monkeypatch.setattr(
        cli, "scaffold_day", lambda year, day: calls.append(("new", year, day))
    )
    return calls


def test_saved_selection_is_used_and_flags_override_it(commands: Calls):
    cli.main(["use", "-y", "2015", "-d", "4"])
    cli.main(["run"])
    cli.main(["run", "-d", "2"])
    cli.main(["run"])
    assert commands == [("run", 2015, 4), ("run", 2015, 2), ("run", 2015, 4)]


def test_saved_year_follows_latest_day(commands: Calls):
    cli.main(["use", "-y", "2015"])
    cli.main(["run"])
    assert commands == [("run", 2015, 5)]


def test_new_without_day_creates_next_day_and_unpins(commands: Calls):
    cli.main(["use", "-y", "2015", "-d", "2"])
    cli.main(["use", "--new"])
    assert commands == [("new", 2015, 6)]
    assert load_selection() == Selection(year=2015)


def test_new_with_day_pins_it(commands: Calls):
    cli.main(["use", "-y", "2015"])
    cli.main(["use", "-d", "9", "--new"])
    cli.main(["run"])
    assert commands == [("new", 2015, 9), ("run", 2015, 9)]


def test_clear_forgets_selection(commands: Calls):
    cli.main(["use", "-y", "2015", "-d", "4"])
    cli.main(["use", "--clear"])
    assert load_selection() == Selection()


def test_corrupt_selection_reports_error(commands: Calls):
    paths.SELECTION_PATH.write_text('{"day": 99}')
    assert cli.main(["run"]) == 1
    assert commands == []
