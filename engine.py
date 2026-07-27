"""Core Nim game state and rules — no UI code lives here.

Keeping the engine UI-free makes it independently testable and reusable
(e.g. for a CLI version or unit tests) without pulling in tkinter.
"""

from random import randint

from config import constants


def random_row():
    return randint(constants.MIN_STICKS, constants.MAX_STICKS)


class NimEngine:
    """Holds the three rows of sticks and whose turn it is.

    Rule: whoever removes the last stick wins.
    """

    def __init__(self):
        self.sticks = [0, 0, 0]
        self.turn = 0
        self.winner = None
        self.over = False
        self.reset()

    def reset(self):
        self.sticks = [random_row() for _ in range(3)]
        self.turn = 0
        self.winner = None
        self.over = False

    def is_legal(self, row, col):
        """A move is legal if it reduces `row` to a smaller, non-negative count."""
        return not self.over and 0 <= col < self.sticks[row]

    def apply_move(self, row, col):
        """Reduce `row` to `col` sticks and advance turn/winner state.

        Returns (mover, previous_count) so the caller can animate exactly
        which sticks were just removed.
        """
        removed_from = self.sticks[row]
        self.sticks[row] = col
        mover = self.turn
        if self.sticks == [0, 0, 0]:
            self.over = True
            self.winner = mover
        else:
            self.turn = 1 - self.turn
        return mover, removed_from
