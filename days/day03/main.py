from dataclasses import dataclass
from enum import StrEnum
from typing import override

from scripts.utils import AbstractPuzzleSolver


class MapSymbol(StrEnum):
    TREE = "#"
    EMPTY = "."


@dataclass
class Tree:
    pos: tuple[int, int]


class PuzzleSolver(AbstractPuzzleSolver):
    @override
    def solve(self) -> tuple[int, int]:
        self.trees = self.get_trees()
        self.map = [[MapSymbol(char) for char in line] for line in self.lines]
        return super().solve()

    def get_trees(self) -> list[list[int]]:
        return [
            [x for x, symbol in enumerate(line) if symbol == MapSymbol.TREE]
            for y, line in enumerate(self.lines)
        ]

    ###########################
    # DAY 03 - First Part
    ###########################

    def _solve_first_part(self) -> int:
        count = 0

        for y, line in enumerate(self.map):
            if len(self.trees[y]) < 2:
                continue

            for i, x in enumerate(self.trees[y]):
                for j, next_x in enumerate(self.trees[y][i + 1 :]):
                    if (next_y := y + next_x - x) > len(self.map[0]) - 1:
                        continue
                    if (
                        self.map[next_y][x] == MapSymbol.TREE
                        and self.map[next_y][next_x] == MapSymbol.TREE
                    ):
                        count += 1

        return count

    ###########################
    # DAY 03 - Second Part
    ###########################

    def _solve_second_part(self) -> int:
        return 0
