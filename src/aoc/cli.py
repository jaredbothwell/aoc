import argparse
import logging
import sys
import webbrowser
from collections.abc import Sequence
from datetime import datetime
from zoneinfo import ZoneInfo

from dotenv import load_dotenv

from aoc.client import puzzle_url, submit_answer
from aoc.errors import AocError
from aoc.examples import load_examples
from aoc.paths import (
    FIRST_YEAR,
    LAST_DAY,
    SOLUTION_TESTS_PATH,
    get_examples_file_path,
    latest_day_in_year,
    resolve_puzzle,
)
from aoc.runner import compute_answers, run_solution
from aoc.scaffold import scaffold_day
from aoc.selection import Selection, clear_selection, load_selection, save_selection

logger = logging.getLogger(__name__)


def year_arg(value: str) -> int:
    year = int(value)
    if year < FIRST_YEAR:
        raise argparse.ArgumentTypeError(f"year must be {FIRST_YEAR} or later")
    return year


def day_arg(value: str) -> int:
    day = int(value)
    if not 1 <= day <= LAST_DAY:
        raise argparse.ArgumentTypeError(f"day must be between 1 and {LAST_DAY}")
    return day


def example_arg(value: str) -> int:
    example = int(value)
    if example < 1:
        raise argparse.ArgumentTypeError("example must be 1 or greater")
    return example


def build_parser() -> argparse.ArgumentParser:
    puzzle = argparse.ArgumentParser(add_help=False)
    puzzle.add_argument(
        "-y", "--year", type=year_arg, help="defaults to `aoc use`, then this year"
    )
    puzzle.add_argument(
        "-d", "--day", type=day_arg, help="defaults to `aoc use`, then today"
    )

    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code helper")
    commands = parser.add_subparsers(dest="command", required=True)

    run = commands.add_parser("run", parents=[puzzle], help="run a solution")
    run.add_argument("-p", "--part", type=int, choices=(1, 2))

    test = commands.add_parser("test", parents=[puzzle], help="run a day's examples")
    test.add_argument(
        "-e", "--example", type=example_arg, help="run only this example (1-based)"
    )
    commands.add_parser("new", parents=[puzzle], help="scaffold a new day")
    commands.add_parser("open", parents=[puzzle], help="open the puzzle in a browser")

    use = commands.add_parser(
        "use", parents=[puzzle], help="remember a year and/or day"
    )
    action = use.add_mutually_exclusive_group()
    action.add_argument("--clear", action="store_true", help="forget the selection")
    action.add_argument(
        "--new",
        action="store_true",
        help="also scaffold the day; without -d, the next day",
    )

    submit = commands.add_parser("submit", parents=[puzzle], help="submit an answer")
    submit.add_argument("-p", "--part", type=int, choices=(1, 2), required=True)
    submit.add_argument("answer", nargs="?", help="defaults to your solution's answer")
    submit.add_argument("--yes", action="store_true", help="skip the confirmation")
    return parser


def run_tests(year: int, day: int, example: int | None) -> int:
    import pytest

    examples_file = get_examples_file_path(year, day)
    if not examples_file.exists():
        raise AocError(f"No examples found at {examples_file}")

    day_id = f"{year}-day{day:02d}"
    if example is None:
        selection = ["-k", day_id]
    else:
        count = len(load_examples(examples_file))
        if example > count:
            raise AocError(
                f"{examples_file.name} has {count} example(s), not {example}"
            )
        selection = [f"{SOLUTION_TESTS_PATH}::test_example[{day_id}-{example}]"]
        return pytest.main(["-q", *selection])
    return pytest.main([str(SOLUTION_TESTS_PATH), "-q", *selection])


def open_puzzle(year: int, day: int) -> None:
    url = puzzle_url(year, day)
    if not webbrowser.open(url):
        raise AocError(f"Could not open a browser; visit {url}")
    logger.info(f"Opened {url}")


def next_day(year: int) -> int:
    latest = latest_day_in_year(year) or 0
    if latest >= LAST_DAY:
        raise AocError(f"{year} already has day {LAST_DAY}")
    return latest + 1


def use_puzzle(
    year: int | None, day: int | None, clear: bool, new: bool, now: datetime
) -> None:
    if clear:
        if year is not None or day is not None:
            raise AocError("--clear cannot be combined with -y or -d")
        clear_selection()
        logger.info("Selection cleared.")
        return

    saved = load_selection()
    selection = Selection(
        year if year is not None else saved.year,
        day if day is not None else saved.day,
    )
    if new:
        if day is None:
            selection = Selection(selection.year, None)
        target_year, _ = resolve_puzzle(selection.year, day, now)
        target_day = day if day is not None else next_day(target_year)
        save_selection(selection)
        scaffold_day(target_year, target_day)
    elif year is not None or day is not None:
        save_selection(selection)

    if selection == Selection():
        logger.info("Nothing selected.")
        return
    target_year, target_day = resolve_puzzle(selection.year, selection.day, now)
    logger.info(
        f"Using {selection.describe()} (now year {target_year} day {target_day})"
    )


def submit(year: int, day: int, part: int, answer: str | None, assume_yes: bool) -> int:
    if answer is None:
        answers = compute_answers(year, day)
        computed = (answers.part1, answers.part2)[part - 1]
        if computed is None:
            raise AocError(f"Part {part} is not implemented yet")
        answer = str(computed)

    if not assume_yes:
        reply = input(f"Submit {answer} for {year} day {day} part {part}? [y/N] ")
        if reply.strip().lower() != "y":
            logger.info("Not submitted.")
            return 1

    result = submit_answer(year, day, part, answer)
    logger.info(result.message)
    return 0 if result.outcome in ("correct", "already_solved") else 1


def main(argv: Sequence[str] | None = None) -> int:
    load_dotenv()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    args = build_parser().parse_args(argv)
    now = datetime.now(ZoneInfo("America/New_York"))

    try:
        if args.command == "use":
            use_puzzle(args.year, args.day, args.clear, args.new, now)
            return 0
        saved = Selection() if args.year and args.day else load_selection()
        year, day = resolve_puzzle(args.year or saved.year, args.day or saved.day, now)
        match args.command:
            case "run":
                run_solution(year, day, args.part)
                return 0
            case "test":
                return run_tests(year, day, args.example)
            case "new":
                scaffold_day(year, day)
                return 0
            case "open":
                open_puzzle(year, day)
                return 0
            case "submit":
                return submit(year, day, args.part, args.answer, args.yes)
    except AocError as e:
        logger.error(e)
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
