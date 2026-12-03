from datetime import datetime
from pathlib import Path

import pytest

from aoc import paths


@pytest.fixture
def years_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    for year, days in {2025: (1, 9), 2026: (1, 2)}.items():
        (tmp_path / f"y{year}").mkdir()
        for day in days:
            (tmp_path / f"y{year}" / f"day{day:02d}.py").touch()
    monkeypatch.setattr(paths, "SOLUTIONS_DIR", tmp_path)
    return tmp_path


def test_explicit_year_and_day_win(years_dir: Path):
    assert paths.resolve_puzzle(2024, 7, datetime(2026, 3, 1)) == (2024, 7)


def test_uses_today_during_advent(years_dir: Path):
    assert paths.resolve_puzzle(None, None, datetime(2026, 12, 4)) == (2026, 4)


def test_falls_back_to_latest_existing_day_outside_advent(years_dir: Path):
    assert paths.resolve_puzzle(None, None, datetime(2027, 3, 1)) == (2026, 2)


def test_year_only_uses_latest_day_in_that_year(years_dir: Path):
    assert paths.resolve_puzzle(2025, None, datetime(2027, 3, 1)) == (2025, 9)


def test_falls_back_to_day_one_when_nothing_exists(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    monkeypatch.setattr(paths, "SOLUTIONS_DIR", tmp_path)
    assert paths.resolve_puzzle(None, None, datetime(2027, 3, 1)) == (2027, 1)
