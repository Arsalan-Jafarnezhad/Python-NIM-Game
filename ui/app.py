"""Application shell: owns the root window and swaps between screens."""

from tkinter import Tk

from config import constants
from config import colors
from ui.game import GameView
from ui.icons import get_app_icon_path
from ui.menu import MenuView
from version import __version__


class NimApp(Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{constants.WINDOW_TITLE} v{__version__}")
        self.geometry(constants.WINDOW_SIZE)
        self.configure(bg=colors.BG)
        self.resizable(False, False)
        self._set_app_icon()

        self.bind("<Escape>", lambda event: self.show_menu())
        self.bind("b", lambda event: self.show_menu())

        self.current = None
        self.show_menu()

    def _set_app_icon(self):
        try:
            self.iconbitmap(get_app_icon_path())
        except Exception:
            pass  # missing/invalid .ico must never prevent the app from starting

    def show_menu(self):
        self._swap(MenuView(self, self.start_game))

    def start_game(self, mode):
        self._swap(GameView(self, mode, self.show_menu))

    def _swap(self, view):
        if self.current:
            self.current.destroy()
        self.current = view
        self.current.pack(fill="both", expand=True)
