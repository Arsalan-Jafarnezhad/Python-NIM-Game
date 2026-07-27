"""The gameplay screen: board, turn status, and round lifecycle.

Supports three modes ("pvc", "pvp", "cvc"); mode-specific behavior is kept
small and localized (`is_human_turn`, `maybe_trigger_computer`) rather than
branching throughout the class.
"""

from tkinter import Frame, Canvas, Label, Button

import ai
from config import fonts
from config import colors
from config import constants
from engine import NimEngine
from geometry import stick_position
from ui.social import SocialBar
from ui.widgets import soft_button

MODE_TITLES = {
    "pvc": "Player vs Computer",
    "pvp": "Player vs Player",
    "cvc": "Computer vs Computer",
}


class GameView(Frame):
    def __init__(self, parent, mode, on_back):
        super().__init__(parent, bg=colors.BG)
        self.mode = mode
        self.on_back = on_back
        self.engine = NimEngine()
        self.stick_ids = {}
        self.animating = False

        self._build_header()
        self._build_canvas()
        self.start_round()

    # -- layout ---------------------------------------------------------
    def _build_header(self):
        top = Frame(self, bg=colors.BG)
        top.pack(fill="x", padx=24, pady=(16, 0))
        SocialBar(top).pack(side="right")

        header = Frame(self, bg=colors.BG)
        header.pack(fill="x", padx=24, pady=(14, 0))

        back = Button(
            header, text="← Menu (Esc)", command=self.on_back, font=fonts.FONT_BACK_BUTTON,
            bg=colors.PANEL, fg=colors.TEXT, activebackground=colors.ACCENT, activeforeground="white",
            bd=0, relief="flat", cursor="hand2", padx=12, pady=6,
        )
        back.pack(side="left")

        Label(
            header, text=MODE_TITLES[self.mode], font=fonts.FONT_HEADER_TITLE, bg=colors.BG, fg=colors.TEXT,
        ).pack(side="left", padx=20)

        self.status = Label(header, text="", font=fonts.FONT_STATUS, bg=colors.BG, fg=colors.SUBTEXT)
        self.status.pack(side="right")

    def _build_canvas(self):
        self.canvas = Canvas(
            self, width=constants.BOARD_WIDTH, height=constants.BOARD_HEIGHT,
            bg=colors.PANEL, highlightthickness=1, highlightbackground=colors.BORDER,
        )
        self.canvas.pack(padx=24, pady=20)

        self.message = Label(self, text="", font=fonts.FONT_MESSAGE, bg=colors.BG, fg=colors.TEXT)
        self.message.pack(pady=(0, 10))

        self.again_btn = soft_button(self, "Play Again", self.start_round)
        # packed only when a round ends, see finish_round()

    # -- board drawing ----------------------------------------------------
    def draw_board(self):
        self.canvas.delete("all")
        self.stick_ids = {}
        for row in range(3):
            for col in range(constants.MAX_STICKS):
                x, y = stick_position(row, col)
                color = colors.STICK_IDLE if col < self.engine.sticks[row] else colors.PANEL
                rect = self.canvas.create_rectangle(
                    x, y, x + constants.STICK_W, y + constants.STICK_H, fill=color, width=0,
                )
                self.stick_ids[(row, col)] = rect
                if col < self.engine.sticks[row]:
                    self.canvas.tag_bind(rect, "<Button-1>", lambda e, r=row, c=col: self.handle_click(r, c))

    # -- round lifecycle ----------------------------------------------------
    def start_round(self):
        self.again_btn.pack_forget()
        self.engine.reset()
        self.animating = False
        self.draw_board()
        self.update_status()
        self.set_message("")
        self.maybe_trigger_computer()

    def update_status(self):
        if self.engine.over:
            return
        if self.mode == "pvc":
            text = "Your turn" if self.engine.turn == 0 else "Computer's turn"
        elif self.mode == "pvp":
            text = f"Player {self.engine.turn + 1}'s turn"
        else:
            text = f"Computer {self.engine.turn + 1} is thinking..."
        self.status.config(text=text)

    def set_message(self, text, is_loss=False):
        self.message.config(text=text, fg=colors.DANGER if is_loss else colors.SUCCESS)

    # -- turn control -----------------------------------------------------
    def is_human_turn(self):
        if self.mode == "pvp":
            return True
        if self.mode == "pvc":
            return self.engine.turn == 0
        return False  # cvc: never human

    def handle_click(self, row, col):
        if self.animating or self.engine.over or not self.is_human_turn():
            return
        if not self.engine.is_legal(row, col):
            return
        self.commit_move(row, col)

    def commit_move(self, row, col):
        player, removed_from = self.engine.apply_move(row, col)
        color = colors.PLAYER_ONE_COLOR if player == 0 else colors.PLAYER_TWO_COLOR
        self.animate_removal(row, col, removed_from, color, self.after_move)

    def after_move(self):
        if self.engine.over:
            self.finish_round()
        else:
            self.update_status()
            self.maybe_trigger_computer()

    def maybe_trigger_computer(self):
        if self.engine.over:
            return
        if self.mode == "cvc" or (self.mode == "pvc" and self.engine.turn == 1):
            self.animating = True
            self.update_status()
            self.after(constants.COMPUTER_DELAY_MS, self.play_computer_move)

    def play_computer_move(self):
        row, col = ai.optimal_move(self.engine.sticks)
        self.commit_move(row, col)

    # -- animation ----------------------------------------------------------
    def animate_removal(self, row, col, removed_from, color, on_done):
        self.animating = True
        remaining = list(range(removed_from - 1, col - 1, -1))

        def step():
            if not remaining:
                self.animating = False
                on_done()
                return
            s = remaining.pop(0)
            self.canvas.itemconfig(self.stick_ids[(row, s)], fill=color)
            self.canvas.tag_unbind(self.stick_ids[(row, s)], "<Button-1>")
            delay = constants.CVC_STEP_MS if self.mode == "cvc" else constants.HUMAN_STEP_MS
            self.after(delay, step)

        step()

    # -- end of round ---------------------------------------------------------
    def finish_round(self):
        self.status.config(text="Game over")
        if self.mode == "pvc":
            won = self.engine.winner == 0
            text = "You win! \U0001F389" if won else "Computer wins. Try again!"
            self.set_message(text, is_loss=not won)
        elif self.mode == "pvp":
            self.set_message(f"Player {self.engine.winner + 1} wins!")
        else:
            self.set_message(f"Computer {self.engine.winner + 1} wins!")
        self.again_btn.pack(pady=(0, 0))
