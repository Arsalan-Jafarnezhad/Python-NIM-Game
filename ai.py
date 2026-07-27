"""Computer-player strategy for Nim.

`optimal_move` plays perfect Nim via the nim-sum rule and never loses from
a winning position. `random_move` is used as a fallback (from a losing
position every move is equally "wrong", so any legal move is fine) and also
to give computer-vs-computer demonstrations some variety.
"""

from random import randint


def optimal_move(state):
    """Return (row, col) — the row to reduce and its new stick count."""
    xored = state[0] ^ state[1] ^ state[2]
    if xored == 0:
        return random_move(state)
    for row in range(3):
        target = state[row] ^ xored
        if target <= state[row]:
            return row, target
    return random_move(state)  # unreachable in practice, kept as a safe fallback


def random_move(state):
    largest = max(state)
    while True:
        row = randint(0, 2)
        if state[row] > (largest > 1):
            break
    col = randint(largest > 1, state[row] - 1)
    return row, col
