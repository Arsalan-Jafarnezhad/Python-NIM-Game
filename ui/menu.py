"""The main menu screen: pick a game mode."""

from tkinter import Frame, Label

from config import fonts
from config import colors
from ui.social import SocialBar
from ui.widgets import soft_button

MODES = (
    ("Player vs Computer", "pvc", "Test your skills against the AI"),
    ("Player vs Player", "pvp", "Play locally with a friend"),
    ("Computer vs Computer", "cvc", "Watch and learn (slow, educational)"),
)


class MenuView(Frame):
    def __init__(self, parent, on_select):
        super().__init__(parent, bg=colors.BG)

        top = Frame(self, bg=colors.BG)
        top.pack(fill="x", padx=24, pady=(20, 0))
        SocialBar(top).pack(side="right")

        Label(self, text="NIM", font=fonts.FONT_LOGO, bg=colors.BG, fg=colors.TEXT).pack()
        Label(
            self, text="A simple game of strategy. Take the last stick to win.",
            font=fonts.FONT_SUBTITLE, bg=colors.BG, fg=colors.SUBTEXT,
        ).pack(pady=(0, 4))

        panel = Frame(self, bg=colors.BG)
        panel.pack()

        for text, mode, subtitle in MODES:
            card = soft_button(panel, text, lambda m=mode: on_select(m), subtitle=subtitle)
            card.pack(pady=4)
