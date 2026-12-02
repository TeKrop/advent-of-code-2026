from enum import StrEnum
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
        self.program: list[Waypoint] = [Waypoint(char) for char in self.line]

        waypoints_list: list[Waypoint] = [
            Waypoint.RED,
            Waypoint.ORANGE,
            Waypoint.YELLOW,
            Waypoint.GREEN,
            Waypoint.BLUE,
            Waypoint.VIOLET,
        ]
        self.distances = self._compute_distances(waypoints_list)

        return super().solve()

    @staticmethod
    def _compute_distances(
        waypoints_list: list[Waypoint],
    ) -> dict[tuple[Waypoint, Waypoint], int]:
        return {
            (first_waypoint, second_waypoint): (6 if i == j else ((j - i) % 6))
            for j, second_waypoint in enumerate(waypoints_list)
            for i, first_waypoint in enumerate(waypoints_list)
        }

    def _get_distance(self, program: list[Waypoint]):
        distance: int = 0

        current_waypoint = Waypoint.RED
        for program_waypoint in program:
            distance += self.distances[(current_waypoint, program_waypoint)]
            current_waypoint = program_waypoint

        return distance

    ###########################
    # DAY 02 - First Part
    ###########################

    def _solve_first_part(self) -> int:
        return self._get_distance(self.program)

    ###########################
    # DAY 02 - Second Part
    ###########################

    def _solve_second_part(self) -> int:
        waypoints_order: list[Waypoint] = [
            Waypoint.RED,
            Waypoint.VIOLET,
            Waypoint.BLUE,
            Waypoint.GREEN,
            Waypoint.YELLOW,
            Waypoint.ORANGE,
        ]
        rearranged_program: list[Waypoint] = sorted(
            self.program, key=waypoints_order.index
        )
        return self._get_distance(rearranged_program)
