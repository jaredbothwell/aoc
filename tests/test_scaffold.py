from pathlib import Path

import pytest

from aoc import paths, scaffold
from aoc.errors import AocError
from aoc.examples import Example, load_examples, render_examples_file


@pytest.mark.parametrize(
    "example",
    [
        Example("plain\ntext", 1, 2),
        Example("back\\slash \"\"\"quoted\" '''triple''' end\""),
        Example("trailing space \n\nno newline", None, 5, {"num_connections": 10}),
        Example(""),
    ],
)
def test_examples_round_trip(example: Example, tmp_path: Path):
    path = tmp_path / "examples.toml"
    path.write_text(render_examples_file([example]))
    assert load_examples(path) == [example]


def test_load_examples_rejects_non_integer_answer(tmp_path: Path):
    path = tmp_path / "examples.toml"
    path.write_text("[[example]]\ninput = 'x'\npart1 = 'oops'\n")
    with pytest.raises(AocError):
        load_examples(path)


def test_scaffold_day_creates_solution_and_examples_when_offline(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    def offline(*_args: object) -> str:
        raise AocError("offline")

    monkeypatch.setattr(paths, "SOLUTIONS_DIR", tmp_path / "solutions")
    monkeypatch.setattr(paths, "INPUTS_DIR", tmp_path / "inputs")
    monkeypatch.setattr(scaffold, "fetch_input", offline)
    monkeypatch.setattr(scaffold, "fetch_puzzle_html", offline)

    scaffold.scaffold_day(2030, 4)

    assert (tmp_path / "solutions" / "y2030" / "day04.py").exists()
    assert load_examples(tmp_path / "solutions" / "y2030" / "day04.toml") == [
        Example("")
    ]
    assert not (tmp_path / "inputs" / "2030" / "day04.txt").exists()
