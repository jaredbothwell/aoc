from collections.abc import Callable
from dataclasses import dataclass

import pytest

from aoc.examples import Example, load_examples
from aoc.paths import SOLUTIONS_DIR, parse_day_file, parse_year_dir
from aoc.runner import load_solution_module


@dataclass(frozen=True)
class Case:
    year: int
    day: int
    example: Example

    @property
    def id(self) -> str:
        return f"{self.year}-day{self.day:02d}"


def discover_cases() -> list[Case]:
    cases: list[Case] = []
    for examples_file in sorted(SOLUTIONS_DIR.glob("y*/day*.toml")):
        year = parse_year_dir(examples_file.parent)
        day = parse_day_file(examples_file)
        if year is None or day is None:
            continue
        cases.extend(
            Case(year, day, example) for example in load_examples(examples_file)
        )
    return cases


def case_ids(cases: list[Case]) -> list[str]:
    counts: dict[str, int] = {}
    ids: list[str] = []
    for case in cases:
        index = counts.get(case.id, 0)
        counts[case.id] = index + 1
        ids.append(f"{case.id}-{index + 1}")
    return ids


CASES = discover_cases()


def tolerate_unimplemented[**P, R](
    function: Callable[P, R],
) -> Callable[P, R | None]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | None:
        try:
            return function(*args, **kwargs)
        except NotImplementedError:
            return None

    return wrapper


def load_solve(case: Case) -> Callable[..., tuple[int | None, int | None]]:
    module = load_solution_module(case.year, case.day)
    for name in ("part1", "part2"):
        function = getattr(module, name, None)
        if callable(function):
            setattr(module, name, tolerate_unimplemented(function))
    return module.solve


@pytest.mark.parametrize("case", CASES, ids=case_ids(CASES))
def test_example(case: Case):
    example = case.example
    if example.part1 is None and example.part2 is None:
        pytest.skip("No expected answers filled in yet")

    try:
        part1, part2 = load_solve(case)(example.input, **example.args)
    except NotImplementedError:
        pytest.skip("Not implemented yet")

    results = [
        (number, expected, actual)
        for number, expected, actual in (
            (1, example.part1, part1),
            (2, example.part2, part2),
        )
        if expected is not None
    ]
    if all(actual is None for _, _, actual in results):
        pytest.skip("Not implemented yet")

    mismatches = [
        f"part {number}: expected {expected}, got {actual}"
        for number, expected, actual in results
        if actual is not None and expected != actual
    ]
    if mismatches:
        pytest.fail("; ".join(mismatches), pytrace=False)
