import html
import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from aoc.errors import AocError

EXAMPLE_PATTERN = re.compile(r"<pre><code>(.*?)</code></pre>", re.DOTALL)
TAG_PATTERN = re.compile(r"<[^>]+>")


@dataclass(frozen=True)
class Example:
    input: str
    part1: int | None = None
    part2: int | None = None
    args: dict[str, int] = field(default_factory=dict)


def extract_first_example(page: str) -> str | None:
    match = EXAMPLE_PATTERN.search(page)
    if match is None:
        return None
    return html.unescape(TAG_PATTERN.sub("", match.group(1))).strip("\n")


def _optional_int(table: dict[str, object], key: str, path: Path) -> int | None:
    value = table.get(key)
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int):
        raise AocError(f"{path}: `{key}` must be an integer")
    return value


def _parse_args(table: dict[str, object], path: Path) -> dict[str, int]:
    raw = table.get("args", {})
    if not isinstance(raw, dict):
        raise AocError(f"{path}: `args` must be a table")
    args: dict[str, int] = {}
    for name, value in raw.items():
        if isinstance(value, bool) or not isinstance(value, int):
            raise AocError(f"{path}: arg `{name}` must be an integer")
        args[name] = value
    return args


def load_examples(path: Path) -> list[Example]:
    try:
        data = tomllib.loads(path.read_text())
    except tomllib.TOMLDecodeError as e:
        raise AocError(f"{path}: invalid TOML: {e}") from e

    tables = data.get("example", [])
    if not isinstance(tables, list):
        raise AocError(f"{path}: expected [[example]] tables")

    examples: list[Example] = []
    for table in tables:
        if not isinstance(table, dict) or not isinstance(table.get("input"), str):
            raise AocError(f"{path}: every [[example]] needs a string `input`")
        examples.append(
            Example(
                input=table["input"],
                part1=_optional_int(table, "part1", path),
                part2=_optional_int(table, "part2", path),
                args=_parse_args(table, path),
            )
        )
    return examples


def _toml_multiline(text: str) -> str:
    if "'''" not in text:
        return f"'''\n{text}'''"
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"""\n{escaped}"""'


def render_example(example: Example) -> str:
    lines = ["[[example]]", f"input = {_toml_multiline(example.input)}"]
    if example.part1 is not None:
        lines.append(f"part1 = {example.part1}")
    if example.part2 is not None:
        lines.append(f"part2 = {example.part2}")
    if example.args:
        pairs = ", ".join(f"{name} = {value}" for name, value in example.args.items())
        lines.append(f"args = {{ {pairs} }}")
    return "\n".join(lines)


def render_examples_file(examples: list[Example]) -> str:
    return "\n\n".join(render_example(example) for example in examples) + "\n"
