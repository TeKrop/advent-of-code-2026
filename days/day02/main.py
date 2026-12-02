from collections.abc import Iterator
from enum import StrEnum
from itertools import cycle
from typing import override

from scripts.utils import AbstractPuzzleSolver


class Waypoint(StrEnum):
    RED = "r"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"


class PuzzleSolver(AbstractPuzzleSolver):
    ###########################
    # DAY 02 - Common Part
    ###########################
    @override
    def solve(self) -> tuple[int, int]:
        self.waypoints_list: list[Waypoint] = [
            Waypoint.RED,
            Waypoint.ORANGE,
            Waypoint.YELLOW,
            Waypoint.GREEN,
            Waypoint.BLUE,
            Waypoint.VIOLET,
        ]
        self.program: list[Waypoint] = [Waypoint(char) for char in self.line]
        return super().solve()

    ###########################
    # DAY 02 - First Part
    ###########################

    def _solve_first_part(self) -> int:
        waypoints_cycle: Iterator[Waypoint] = cycle(self.waypoints_list)
        program_iterator: Iterator[Waypoint] = iter(self.program)
        total_distance: int = 0

        try:
            next(waypoints_cycle)
            while waypoint := next(program_iterator):
                distance: int = 0
                while next(waypoints_cycle) != waypoint:
                    distance += 1
                    continue
                total_distance += distance + 1
        except StopIteration:
            pass

        return total_distance

    ###########################
    # DAY 02 - Second Part
    ###########################

    def _solve_second_part(self) -> int:
        return 0
