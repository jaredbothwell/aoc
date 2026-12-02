import importlib
import re
from collections.abc import Callable
from dataclasses import dataclass

import pytest

from aoc.examples import Example, load_examples
from aoc.paths import YEARS_DIR, get_solution_module_name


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
    for examples_file in sorted(YEARS_DIR.glob("*/day*/examples.toml")):
        year = int(examples_file.parent.parent.name)
        day = int(re.sub(r"\D", "", examples_file.parent.name))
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
        ids.append(f"{case.id}-{index}")
    return ids


CASES = discover_cases()


def load_solve(case: Case) -> Callable[..., tuple[int, int]]:
    return importlib.import_module(get_solution_module_name(case.year, case.day)).solve


@pytest.mark.parametrize("case", CASES, ids=case_ids(CASES))
def test_example(case: Case):
    example = case.example
    if example.part1 is None and example.part2 is None:
        pytest.skip("No expected answers filled in yet")

    part1, part2 = load_solve(case)(example.input, **example.args)

    if example.part1 is not None:
        assert part1 == example.part1
    if example.part2 is not None:
        assert part2 == example.part2
