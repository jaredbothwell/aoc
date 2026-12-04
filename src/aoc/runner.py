import importlib.util
import logging
import time
from collections.abc import Callable, Generator
from contextlib import contextmanager
from dataclasses import dataclass
from types import ModuleType

from aoc.errors import AocError
from aoc.paths import format_day, get_input_file_path, get_solution_file_path

logger = logging.getLogger(__name__)

TIMED_FUNCTIONS = ("parse_input", "part1", "part2")


@dataclass(frozen=True)
class Answers:
    part1: int | None
    part2: int | None
    parse_seconds: float | None
    part1_seconds: float | None
    part2_seconds: float | None
    total_seconds: float


def load_input(year: int, day: int) -> str:
    input_file = get_input_file_path(year, day)
    if not input_file.exists():
        raise AocError(f"Input file not found: {input_file}")
    input_data = input_file.read_text().strip()
    if not input_data:
        raise AocError(f"Input file {input_file} is empty.")
    return input_data


def tolerate_unimplemented[**P, R](
    function: Callable[P, R],
) -> Callable[P, R | None]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | None:
        try:
            return function(*args, **kwargs)
        except NotImplementedError:
            return None

    return wrapper


def load_solution_module(year: int, day: int) -> ModuleType:
    path = get_solution_file_path(year, day)
    if not path.exists():
        raise AocError(f"No solution found at {path}")
    module_name = f"solutions.y{year}.{format_day(day)}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise AocError(f"Could not load {path}")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except ImportError as e:
        raise AocError(f"Could not import {path}: {e}") from e
    for name in ("part1", "part2"):
        function = getattr(module, name, None)
        if callable(function):
            setattr(module, name, tolerate_unimplemented(function))
    return module


def timed[**P, R](function: Callable[P, R], durations: list[float]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            durations.append(time.perf_counter() - start)

    return wrapper


@contextmanager
def timed_functions(module: ModuleType) -> Generator[dict[str, list[float]]]:
    durations: dict[str, list[float]] = {}
    originals: dict[str, Callable[..., object]] = {}
    for name in TIMED_FUNCTIONS:
        original = getattr(module, name, None)
        if callable(original):
            originals[name] = original
            durations[name] = []
            setattr(module, name, timed(original, durations[name]))
    try:
        yield durations
    finally:
        for name, original in originals.items():
            setattr(module, name, original)


def compute_answers(year: int, day: int) -> Answers:
    module = load_solution_module(year, day)
    solve = getattr(module, "solve", None)
    if not callable(solve):
        raise AocError(f"No solve() function found in {module.__name__}")
    input_data = load_input(year, day)

    with timed_functions(module) as durations:
        start = time.perf_counter()
        part1, part2 = solve(input_data)
        total = time.perf_counter() - start

    return Answers(
        part1=part1,
        part2=part2,
        parse_seconds=sum(durations["parse_input"])
        if durations.get("parse_input")
        else None,
        part1_seconds=sum(durations["part1"]) if durations.get("part1") else None,
        part2_seconds=sum(durations["part2"]) if durations.get("part2") else None,
        total_seconds=total,
    )


def format_duration(seconds: float) -> str:
    if seconds < 0.001:
        return f"{seconds * 1_000_000:.0f}µs"
    if seconds < 1:
        return f"{seconds * 1000:.1f}ms"
    if seconds < 60:
        return f"{seconds:.2f}s"
    minutes, remainder = divmod(seconds, 60)
    return f"{int(minutes)}m {remainder:.1f}s"


def format_table(rows: list[tuple[str, str, str]]) -> str:
    header = ("", "Answer", "Time")
    all_rows = [header, *rows]
    widths = [max(len(row[i]) for row in all_rows) for i in range(3)]

    def line(left: str, middle: str, right: str) -> str:
        return left + middle.join("─" * (width + 2) for width in widths) + right

    def render(row: tuple[str, str, str]) -> str:
        label, answer, duration = row
        return f"│ {label:<{widths[0]}} │ {answer:>{widths[1]}} │ {duration:>{widths[2]}} │"

    *body, total = rows
    return "\n".join(
        [
            line("┌", "┬", "┐"),
            render(header),
            line("├", "┼", "┤"),
            *(render(row) for row in body),
            line("├", "┼", "┤"),
            render(total),
            line("└", "┴", "┘"),
        ]
    )


def run_solution(year: int, day: int, part: int | None) -> None:
    answers = compute_answers(year, day)

    def duration(seconds: float | None) -> str:
        return format_duration(seconds) if seconds is not None else "—"

    rows = [("Parse", "", duration(answers.parse_seconds))]
    for number, answer, seconds in (
        (1, answers.part1, answers.part1_seconds),
        (2, answers.part2, answers.part2_seconds),
    ):
        if part not in (None, number):
            continue
        if answer is None:
            rows.append((f"Part {number}", "not implemented", "—"))
        else:
            rows.append((f"Part {number}", str(answer), duration(seconds)))
    rows.append(("Total", "", format_duration(answers.total_seconds)))

    logger.info(f"Year {year} day {day}")
    logger.info(format_table(rows))
