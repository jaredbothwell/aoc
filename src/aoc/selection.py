import json
import logging
from dataclasses import asdict, dataclass

from aoc import paths
from aoc.errors import AocError

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Selection:
    year: int | None = None
    day: int | None = None

    def describe(self) -> str:
        year = "default year" if self.year is None else f"year {self.year}"
        day = "latest or today's day" if self.day is None else f"day {self.day}"
        return f"{year}, {day}"


def _saved_int(data: dict[object, object], key: str) -> int | None:
    value = data.get(key)
    if value is None:
        return None
    in_range = type(value) is int and (
        value >= paths.FIRST_YEAR if key == "year" else 1 <= value <= paths.LAST_DAY
    )
    if not in_range:
        raise ValueError(f"invalid {key}: {value!r}")
    return value


def load_selection() -> Selection:
    path = paths.SELECTION_PATH
    if not path.exists():
        return Selection()
    try:
        data = json.loads(path.read_text())
        if not isinstance(data, dict):
            raise ValueError("expected an object")
        return Selection(_saved_int(data, "year"), _saved_int(data, "day"))
    except ValueError as e:
        raise AocError(f"{path}: {e}. Run `aoc use --clear` to reset it.") from e


def save_selection(selection: Selection) -> None:
    paths.SELECTION_PATH.write_text(json.dumps(asdict(selection)) + "\n")


def clear_selection() -> None:
    paths.SELECTION_PATH.unlink(missing_ok=True)
