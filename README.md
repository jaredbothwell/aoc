# Advent of Code

My Advent of Code solutions, plus an `aoc` CLI to scaffold, run, test and submit
days. Inspired by [hudl-advent-of-code](https://github.com/BDannowitzHudl/hudl-advent-of-code).

## Setup

```sh
uv sync
cp .env.example .env   # then set AOC_SESSION_TOKEN to your adventofcode.com session cookie
```

## Usage

`-y/--year` and `-d/--day` are optional. During December they default to today;
otherwise they default to the latest day in the repo.

```sh
uv run aoc new -d 3             # create the day, fetch input and the first example
uv run aoc open -d 3            # open the puzzle page in your browser
uv run aoc test -d 3            # run that day's examples
uv run aoc test -d 3 -e 2       # run only the 2nd example
uv run aoc run -d 3             # run against your real input, with timing
uv run aoc run -d 3 -p 2        # show only part 2
uv run aoc submit -d 3 -p 1     # submit your computed answer (asks first)
uv run aoc submit -p 1 1234     # submit a specific answer
```

Each day is a pair of files in `solutions/y<year>/`: `dayNN.py` (exposing `solve`)
and `dayNN.toml` (examples). Your real puzzle input is stored in
`inputs/<year>/dayNN.txt` (gitignored). The `src/aoc` package holds only the tooling.

```toml
[[example]]
input = '''
1 2 3
'''
part1 = 6
part2 = 12
args = { num_connections = 10 }
```

`part1`, `part2` and `args` are optional. A missing answer is not asserted, and an
example with neither answer is skipped. `args` are passed to `solve` as keyword
arguments. `tests/test_solutions.py` discovers every `dayNN.toml` and runs it.

## Checks

```sh
uv run pytest
uv run ruff check && uv run ruff format --check
uv run ty check
```
