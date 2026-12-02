from datetime import datetime
from pathlib import Path

PACKAGE_DIR = Path(__file__).parent
YEARS_DIR = PACKAGE_DIR / "years"
REPO_ROOT = PACKAGE_DIR.parents[1]
INPUTS_DIR = REPO_ROOT / "inputs"
SOLUTION_TESTS_PATH = REPO_ROOT / "tests" / "test_solutions.py"

solution_file_name = "solution.py"
examples_file_name = "examples.toml"
template_dir = PACKAGE_DIR / "templates"

solution_template_file_path = template_dir / solution_file_name

FIRST_YEAR = 2015
LAST_DAY = 25


def format_day(day: int) -> str:
    return f"day{day:02d}"


def format_year(year: int) -> str:
    return str(year)


def get_day_path(year: int, day: int) -> Path:
    return YEARS_DIR / format_year(year) / format_day(day)


def get_input_file_path(year: int, day: int) -> Path:
    return INPUTS_DIR / format_year(year) / f"{format_day(day)}.txt"


def get_examples_file_path(year: int, day: int) -> Path:
    return get_day_path(year, day) / examples_file_name


def get_solution_file_path(year: int, day: int) -> Path:
    return get_day_path(year, day) / solution_file_name


def get_solution_module_name(year: int, day: int) -> str:
    return f"aoc.years.{format_year(year)}.{format_day(day)}.solution"


def _existing_days(year_dir: Path) -> list[int]:
    return sorted(
        int(day_dir.name.removeprefix("day"))
        for day_dir in year_dir.glob("day[0-9][0-9]")
        if day_dir.is_dir()
    )


def latest_day_in_year(year: int) -> int | None:
    days = _existing_days(YEARS_DIR / format_year(year))
    return days[-1] if days else None


def latest_puzzle() -> tuple[int, int] | None:
    years = sorted(
        (int(year_dir.name) for year_dir in YEARS_DIR.glob("[0-9][0-9][0-9][0-9]")),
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
