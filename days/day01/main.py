from collections import Counter
from math import prod
from typing import override

from scripts.utils import AbstractPuzzleSolver


class PuzzleSolver(AbstractPuzzleSolver):
    ###########################
    # DAY 01 - Common Part
    ###########################
    @override
    def solve(self) -> tuple[int, int]:
        self.sorted_containers: list[int] = [
            int(container_id) for container_id, _ in Counter(self.lines).most_common()
        ]
        return super().solve()

    ###########################
    # DAY 01 - First Part
    ###########################

    def _solve_first_part(self) -> int:
        return prod(self.sorted_containers[:3])

    ###########################
    # DAY 01 - Second Part
    ###########################

    def _solve_second_part(self) -> int:
        return prod(self.sorted_containers[-3:])
