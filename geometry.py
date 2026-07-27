"""Pure layout math for placing sticks on the game board canvas."""

from config import constants


def stick_position(row, col):
    """Return the (x, y) top-left pixel position of a stick in the grid.

    Sticks are grouped into packets of 5 with extra spacing between
    packets, purely for visual readability on large rows.
    """
    packet, remainder = divmod(col, 5)
    x = (
        constants.BOARD_X
        + packet * (5 * (constants.STICK_W + constants.STICK_GAP) + constants.PACKET_GAP)
        + remainder * (constants.STICK_W + constants.STICK_GAP)
    )
    y = constants.BOARD_Y + row * constants.ROW_GAP
    return x, y
