import re
from datetime import datetime
from pathlib import Path

PACKAGE_DIR = Path(__file__).parent
REPO_ROOT = PACKAGE_DIR.parents[1]
SOLUTIONS_DIR = REPO_ROOT / "solutions"
INPUTS_DIR = REPO_ROOT / "inputs"
SELECTION_PATH = REPO_ROOT / ".aoc-puzzle"
SOLUTION_TESTS_PATH = REPO_ROOT / "tests" / "test_solutions.py"
template_dir = PACKAGE_DIR / "templates"
solution_template_file_path = template_dir / "solution.py"

FIRST_YEAR = 2015
LAST_DAY = 25

YEAR_DIR_PATTERN = re.compile(r"y(\d{4})")
DAY_FILE_PATTERN = re.compile(r"day(\d{2})")


def format_day(day: int) -> str:
    return f"day{day:02d}"


def get_year_solutions_dir(year: int) -> Path:
    return SOLUTIONS_DIR / f"y{year}"


def get_input_file_path(year: int, day: int) -> Path:
    return INPUTS_DIR / str(year) / f"{format_day(day)}.txt"


def get_solution_file_path(year: int, day: int) -> Path:
    return get_year_solutions_dir(year) / f"{format_day(day)}.py"


def get_examples_file_path(year: int, day: int) -> Path:
    return get_year_solutions_dir(year) / f"{format_day(day)}.toml"


def parse_year_dir(path: Path) -> int | None:
    match = YEAR_DIR_PATTERN.fullmatch(path.name)
    return int(match.group(1)) if match else None


def parse_day_file(path: Path) -> int | None:
    match = DAY_FILE_PATTERN.fullmatch(path.stem)
    return int(match.group(1)) if match else None


def latest_day_in_year(year: int) -> int | None:
    days = [
        day
        for path in get_year_solutions_dir(year).glob("day*.py")
        if (day := parse_day_file(path)) is not None
    ]
    return max(days, default=None)


def latest_puzzle() -> tuple[int, int] | None:
    years = sorted(
        (
            year
            for path in SOLUTIONS_DIR.glob("y*")
            if (year := parse_year_dir(path)) is not None
        ),
        reverse=True,
    )
    for year in years:
        day = latest_day_in_year(year)
        if day is not None:
            return year, day
    return None


def default_puzzle(now: datetime) -> tuple[int, int]:
    if now.month == 12 and now.day <= LAST_DAY:
        return now.year, now.day
    return latest_puzzle() or (now.year, 1)


def resolve_puzzle(year: int | None, day: int | None, now: datetime) -> tuple[int, int]:
    default_year, default_day = default_puzzle(now)
    resolved_year = year if year is not None else default_year
    if day is not None:
        return resolved_year, day
    if resolved_year == default_year:
        return resolved_year, default_day
    return resolved_year, latest_day_in_year(resolved_year) or 1
