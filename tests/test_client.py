import pytest

from aoc.client import classify_submission


@pytest.mark.parametrize(
    ("page", "outcome"),
    [
        (
            "<article><p>That's the right answer! <a>[Continue]</a></p></article>",
            "correct",
        ),
        (
            "<article><p>That's not the right answer; too high.</p></article>",
            "incorrect",
        ),
        (
            "<article><p>You gave an answer too recently; wait.</p></article>",
            "too_recent",
        ),
        (
            "<article><p>You don't seem to be solving the right level.  "
            "Did you already complete it?</p></article>",
            "already_solved",
        ),
        ("<article><p>Something else</p></article>", "unknown"),
    ],
)
def test_classify_submission(page: str, outcome: str):
    assert classify_submission(page).outcome == outcome


def test_classify_submission_strips_markup():
    result = classify_submission(
        "<article><p>That's <em>not</em> the right answer.</p></article>"
    )
    assert result.message == "That's not the right answer."
