import logging

from aoc.client import fetch_input, fetch_puzzle_html
from aoc.errors import AocError
from aoc.examples import Example, extract_first_example, render_examples_file
from aoc.paths import (
    get_examples_file_path,
    get_input_file_path,
    get_solution_file_path,
    get_year_solutions_dir,
    solution_template_file_path,
)

logger = logging.getLogger(__name__)


def create_input_file(year: int, day: int) -> None:
    input_file_path = get_input_file_path(year, day)
    input_file_path.parent.mkdir(parents=True, exist_ok=True)
    if input_file_path.exists() and input_file_path.read_text().strip():
        logger.info(f"Input file already exists at {input_file_path}, skipping.")
        return
    try:
        input_file_path.write_text(fetch_input(year, day))
    except AocError as e:
        logger.error(f"Could not fetch input: {e}")
        return
    logger.info(f"Created input file at {input_file_path}")


def create_examples_file(year: int, day: int) -> None:
    examples_file_path = get_examples_file_path(year, day)
    if examples_file_path.exists():
        logger.info(f"Examples file already exists at {examples_file_path}, skipping.")
        return
    example_input = ""
    try:
        example_input = extract_first_example(fetch_puzzle_html(year, day)) or ""
    except AocError as e:
        logger.warning(f"Could not fetch example: {e}")
    if not example_input:
        logger.warning("No example found; fill in the example input by hand.")
    examples_file_path.write_text(render_examples_file([Example(example_input)]))
    logger.info(f"Created examples file at {examples_file_path}")


def create_solution_file(year: int, day: int) -> None:
    solution_file_path = get_solution_file_path(year, day)
    if solution_file_path.exists():
        logger.info(f"Solution file already exists at {solution_file_path}, skipping.")
        return
    solution_file_path.write_text(solution_template_file_path.read_text())
    logger.info(f"Created solution file at {solution_file_path}")


def scaffold_day(year: int, day: int) -> None:
    get_year_solutions_dir(year).mkdir(parents=True, exist_ok=True)
    create_input_file(year, day)
    create_examples_file(year, day)
    create_solution_file(year, day)
    logger.info(f"Scaffolded AoC {year} day {day:02d}")
