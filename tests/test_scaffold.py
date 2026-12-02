from pathlib import Path

import pytest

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
