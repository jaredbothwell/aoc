from dataclasses import dataclass
from enum import Enum
from typing import Self


class Direction(Enum):
    UP = (0, 1)
    DOWN = (0, -1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

    def __init__(self, dx: int, dy: int) -> None:
        self.dx = dx
        self.dy = dy


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def move(self, direction: Direction, n: int = 1) -> Self:
        return type(self)(
            self.x + direction.dx * n,
            self.y + direction.dy * n,
        )

    def up(self, n: int = 1) -> Self:
        return self.move(Direction.UP, n)

    def down(self, n: int = 1) -> Self:
        return self.move(Direction.DOWN, n)

    def left(self, n: int = 1) -> Self:
        return self.move(Direction.LEFT, n)

    def right(self, n: int = 1) -> Self:
        return self.move(Direction.RIGHT, n)
