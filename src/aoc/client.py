import html
import logging
import os
import re
from dataclasses import dataclass
from typing import Literal

import requests

from aoc.errors import AocError

logger = logging.getLogger(__name__)

BASE_URL = "https://adventofcode.com"
USER_AGENT = "aoc-cli (personal Advent of Code solutions repo)"
TIMEOUT_SECONDS = 15

SubmissionOutcome = Literal[
    "correct", "incorrect", "too_recent", "already_solved", "unknown"
]


@dataclass(frozen=True)
class SubmissionResult:
    outcome: SubmissionOutcome
    message: str


def _session() -> requests.Session:
    token = os.getenv("AOC_SESSION_TOKEN")
    if not token:
        raise AocError("AOC_SESSION_TOKEN environment variable not set.")
    session = requests.Session()
    session.cookies.set("session", token)
    session.headers["User-Agent"] = USER_AGENT
    return session


def _request(method: str, url: str, data: dict[str, str] | None = None) -> str:
    try:
        response = _session().request(method, url, data=data, timeout=TIMEOUT_SECONDS)
    except requests.RequestException as e:
        raise AocError(f"Request to {url} failed: {e}") from e
    if not response.ok:
        raise AocError(f"{url} returned {response.status_code} {response.reason}")
    return response.text


def fetch_input(year: int, day: int) -> str:
    text = _request("GET", f"{BASE_URL}/{year}/day/{day}/input")
    if not text.strip():
        raise AocError(f"Input for {year} day {day} came back empty.")
    return text


def puzzle_url(year: int, day: int) -> str:
    return f"{BASE_URL}/{year}/day/{day}"


def fetch_puzzle_html(year: int, day: int) -> str:
    return _request("GET", puzzle_url(year, day))


def classify_submission(page: str) -> SubmissionResult:
    article = re.search(r"<article>(.*?)</article>", page, re.DOTALL)
    body = article.group(1) if article else page
    message = " ".join(html.unescape(re.sub(r"<[^>]+>", "", body)).split())

    outcome: SubmissionOutcome
    if "That's the right answer" in message:
        outcome = "correct"
    elif "not the right answer" in message:
        outcome = "incorrect"
    elif "answer too recently" in message:
        outcome = "too_recent"
    elif "Did you already complete it" in message:
        outcome = "already_solved"
    else:
        outcome = "unknown"
    return SubmissionResult(outcome, message)


def submit_answer(year: int, day: int, part: int, answer: str) -> SubmissionResult:
    page = _request(
        "POST",
        f"{BASE_URL}/{year}/day/{day}/answer",
        data={"level": str(part), "answer": answer},
    )
    return classify_submission(page)
