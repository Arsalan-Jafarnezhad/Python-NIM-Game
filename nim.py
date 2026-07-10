"""Nim — a modern Tkinter implementation with three modes:
Player vs Computer, Player vs Player, and Computer vs Computer (slow, educational).

Rule: whoever removes the last stick wins.
"""

import sys
from pathlib import Path
from random import randint
from webbrowser import open_new_tab
from tkinter import Tk, Frame, Canvas, Label, Button, PhotoImage, messagebox

try:
    from PIL import Image, ImageTk

    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


def resource_path(relative_path):
    try:
        base_path = Path(sys._MEIPASS)
    except AttributeError:
        base_path = Path(__file__).parent
    return base_path / relative_path


# ---------------------------------------------------------------------------
# Theme — dark + dark-blue
# ---------------------------------------------------------------------------
WINDOW_SIZE = "860x600+250+100"

BG = "#020617"  # app background
PANEL = "#030712"  # cards / panels
PANEL_SOFT = "#1e3a8a"  # softer card, e.g. menu buttons
BORDER = "#475569"
TEXT = "#dbeafe"
SUBTEXT = "#93c5fd"
ACCENT = "#1d4ed8"  # dark blue accent
ACCENT_HOVER = "#2563eb"
ACCENT_SOFT = "#172554"  # hover background for soft cards
DANGER = "#ef4444"
SUCCESS = "#22c55e"

P0_COLOR = "#3b82f6"  # player 1 removal color (blue)
P1_COLOR = "#6366f1"  # player 2 / computer removal color (violet)
STICK_IDLE = "#2a3347"

MIN_STICKS = 7
MAX_STICKS = 31

STICK_W, STICK_H = 14, 44
STICK_GAP = 4
PACKET_GAP = 18
ROW_GAP = 90
BOARD_X, BOARD_Y = 40, 40

COMPUTER_DELAY_MS = 700
CVC_STEP_MS = 220
ICON_SIZE = 22

# ---------------------------------------------------------------------------
# Social links — update these to point at your own profiles
# ---------------------------------------------------------------------------
GITHUB_URL = "https://github.com/arsalan-jafarnezhad/python-nim-game/"
TELEGRAM_URL = "https://t.me/axiomlite/"
LINKEDIN_URL = "https://linkedin.com/in/arsalan-jafarnehzad/"


def random_row():
    return randint(MIN_STICKS, MAX_STICKS)


def stick_position(row, col):
    packet, remainder = divmod(col, 5)
    x = (
        BOARD_X
        + packet * (5 * (STICK_W + STICK_GAP) + PACKET_GAP)
        + remainder * (STICK_W + STICK_GAP)
    )
    y = BOARD_Y + row * ROW_GAP
    return x, y


def optimal_move(state):
    """Nim-sum strategy; falls back to a random legal move."""
    xored = state[0] ^ state[1] ^ state[2]
    if xored == 0:
        return random_move(state)
    for row in range(3):
        target = state[row] ^ xored
        if target <= state[row]:
            return row, target


def random_move(state):
    largest = max(state)
    while True:
        row = randint(0, 2)
        if state[row] > (largest > 1):
            break
    col = randint(largest > 1, state[row] - 1)
    return row, col


def load_icon(path, size):
    """Load and resize an icon safely. Returns None if unavailable so
    callers can fall back to a text badge instead of crashing."""
    try:
        if PIL_AVAILABLE:
            img = Image.open(path).convert("RGBA")
            img = img.resize((size, size), Image.LANCZOS)
            return ImageTk.PhotoImage(img)

        img = PhotoImage(file=path)
        current_w = img.width() or size
        if current_w > size:
            factor = max(1, round(current_w / size))
            img = img.subsample(factor, factor)
        elif current_w < size:
            factor = max(1, round(size / current_w))
            img = img.zoom(factor, factor)
        return img
    except Exception:
        return None


# ---------------------------------------------------------------------------
# Game engine (pure logic, no UI)
# ---------------------------------------------------------------------------
class NimEngine:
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
        return not self.over and 0 <= col < self.sticks[row]

    def apply_move(self, row, col):
        """Reduce a row to `col` sticks. Returns (mover, previous_count)."""
        removed_from = self.sticks[row]
        self.sticks[row] = col
        mover = self.turn
        if self.sticks == [0, 0, 0]:
            self.over = True
            self.winner = mover
        else:
            self.turn = 1 - self.turn
        return mover, removed_from


# ---------------------------------------------------------------------------
# Shared UI components
# ---------------------------------------------------------------------------
def soft_button(parent, text, command, subtitle=None, width=30):
    """A rounded-feeling, softer card-style button used on the menu."""
    card = Frame(
        parent, bg=PANEL_SOFT, highlightthickness=1, highlightbackground=BORDER
    )

    def on_enter(_e):
        card.config(bg=ACCENT_SOFT, highlightbackground=ACCENT)
        title.config(bg=ACCENT_SOFT)
        if sub_label:
            sub_label.config(bg=ACCENT_SOFT)

    def on_leave(_e):
        card.config(bg=PANEL_SOFT, highlightbackground=BORDER)
        title.config(bg=PANEL_SOFT)
        if sub_label:
            sub_label.config(bg=PANEL_SOFT)

    inner = Frame(card, bg=PANEL_SOFT, cursor="hand2")
    inner.pack(fill="both", expand=True, padx=24, pady=16)

    title = Label(
        inner,
        text=text,
        font=("Segoe UI", 14, "bold"),
        bg=PANEL_SOFT,
        fg=TEXT,
        anchor="w",
        pady=0,
    )
    if subtitle:
        card.configure(width=420, height=90)
        title.pack(fill="both")
    else:
        card.configure(width=420, height=60)
        title.configure(anchor="center")
        title.pack(fill="both")

    sub_label = None
    if subtitle:
        sub_label = Label(
            inner,
            text=subtitle,
            font=("Segoe UI", 9),
            bg=PANEL_SOFT,
            fg=SUBTEXT,
            anchor="w",
        )
        sub_label.pack(fill="both", pady=(6, 0))

    for widget in (card, inner, title, sub_label):
        if widget is None:
            continue
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)
        widget.bind("<Button-1>", lambda _e: command())
    card.pack_propagate(False)
    return card


class SocialBar(Frame):
    """Top-right row of social icons, reusable across every screen."""

    _icon_cache = {}

    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self._load_icons()

        badge = Frame(self, bg=PANEL, highlightthickness=1, highlightbackground=BORDER)
        badge.pack()

        Label(
            badge,
            text="Follow",
            font=("Segoe UI", 10, "bold"),
            bg=PANEL,
            fg=ACCENT_HOVER,
        ).pack(side="left", padx=(14, 10), pady=10)

        self._make_link(badge, self._icon_cache.get("github"), "GH", GITHUB_URL)
        self._make_link(badge, self._icon_cache.get("telegram"), "TG", TELEGRAM_URL)
        self._make_link(badge, self._icon_cache.get("linkedin"), "in", LINKEDIN_URL)

        Frame(badge, bg=PANEL, width=8).pack(side="left")  # right padding

    @classmethod
    def _load_icons(cls):
        if cls._icon_cache:
            return
        cls._icon_cache["github"] = load_icon(resource_path("assets/images/github.png"), ICON_SIZE)
        cls._icon_cache["telegram"] = load_icon(resource_path("assets/images/telegram.png"), ICON_SIZE)
        cls._icon_cache["linkedin"] = load_icon(resource_path("assets/images/linkedin.png"), ICON_SIZE)

    def _make_link(self, parent, icon, fallback_text, url):
        common = dict(
            command=lambda: self._open(url),
            bg=PANEL,
            activebackground=ACCENT_SOFT,
            bd=0,
            relief="flat",
            cursor="hand2",
            highlightthickness=0,
        )
        if icon is not None:
            btn = Button(parent, image=icon, **common)
            btn.image = icon
        else:
            btn = Button(
                parent,
                text=fallback_text,
                fg=TEXT,
                font=("Segoe UI", 9, "bold"),
                width=3,
                **common,
            )
        btn.pack(side="left", padx=4, pady=10)
        btn.bind("<Enter>", lambda e: btn.config(bg=ACCENT_SOFT))
        btn.bind("<Leave>", lambda e: btn.config(bg=PANEL))
        return btn

    @staticmethod
    def _open(url):
        try:
            open_new_tab(url)
        except Exception:
            messagebox.showerror("Could Not Open Link", f"Unable to open:\n{url}")


# ---------------------------------------------------------------------------
# Menu screen
# ---------------------------------------------------------------------------
class MenuView(Frame):
    def __init__(self, parent, on_select):
        super().__init__(parent, bg=BG)

        top = Frame(self, bg=BG)
        top.pack(fill="x", padx=24, pady=(20, 0))
        SocialBar(top).pack(side="right")

        Label(self, text="NIM", font=("Segoe UI", 46, "bold"), bg=BG, fg=TEXT).pack(
            pady=(0, 0)
        )
        Label(
            self,
            text="A simple game of strategy. Take the last stick to win.",
            font=("Segoe UI", 12),
            bg=BG,
            fg=SUBTEXT,
        ).pack(pady=(0, 4))

        panel = Frame(self, bg=BG)
        panel.pack()

        modes = [
            ("Player vs Computer", "pvc", "Test your skills against the AI"),
            ("Player vs Player", "pvp", "Play locally with a friend"),
            ("Computer vs Computer", "cvc", "Watch and learn (slow, educational)"),
        ]
        for text, mode, subtitle in modes:
            card = soft_button(
                panel, text, lambda m=mode: on_select(m), subtitle=subtitle
            )
            card.pack(pady=4)


# ---------------------------------------------------------------------------
# Game screen
# ---------------------------------------------------------------------------
class GameView(Frame):
    def __init__(self, parent, mode, on_back):
        super().__init__(parent, bg=BG)
        self.mode = mode
        self.on_back = on_back
        self.engine = NimEngine()
        self.stick_ids = {}
        self.animating = False

        self._build_header()
        self._build_canvas()
        self.start_round()

    # -- layout -------------------------------------------------------------
    def _build_header(self):
        top = Frame(self, bg=BG)
        top.pack(fill="x", padx=24, pady=(16, 0))
        SocialBar(top).pack(side="right")

        header = Frame(self, bg=BG)
        header.pack(fill="x", padx=24, pady=(14, 0))

        back = Button(
            header,
            text="← Menu (Esc)",
            command=self.on_back,
            font=("Segoe UI", 10, "bold"),
            bg=PANEL,
            fg=TEXT,
            activebackground=ACCENT,
            activeforeground="white",
            bd=0,
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=6,
        )
        back.pack(side="left")

        titles = {
            "pvc": "Player vs Computer",
            "pvp": "Player vs Player",
            "cvc": "Computer vs Computer",
        }
        Label(
            header,
            text=titles[self.mode],
            font=("Segoe UI", 16, "bold"),
            bg=BG,
            fg=TEXT,
        ).pack(side="left", padx=20)

        self.status = Label(header, text="", font=("Segoe UI", 11), bg=BG, fg=SUBTEXT)
        self.status.pack(side="right")

    def _build_canvas(self):
        self.canvas = Canvas(
            self,
            width=780,
            height=340,
            bg=PANEL,
            highlightthickness=1,
            highlightbackground=BORDER,
        )
        self.canvas.pack(padx=24, pady=20)

        self.message = Label(
            self, text="", font=("Segoe UI", 13, "bold"), bg=BG, fg=TEXT
        )
        self.message.pack(pady=(0, 10))

        self.again_btn = soft_button(self, "Play Again", self.start_round, width=20)
        # packed only when a round ends

    # -- board drawing --------------------------------------------------------
    def draw_board(self):
        self.canvas.delete("all")
        self.stick_ids = {}
        for row in range(3):
            for col in range(MAX_STICKS):
                x, y = stick_position(row, col)
                color = STICK_IDLE if col < self.engine.sticks[row] else PANEL
                rect = self.canvas.create_rectangle(
                    x, y, x + STICK_W, y + STICK_H, fill=color, width=0
                )
                self.stick_ids[(row, col)] = rect
                if col < self.engine.sticks[row]:
                    self.canvas.tag_bind(
                        rect,
                        "<Button-1>",
                        lambda e, r=row, c=col: self.handle_click(r, c),
                    )

    # -- round lifecycle ------------------------------------------------------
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

    def set_message(self, text):
        if self.mode == "pvc":
            if self.engine.winner == 1:
                self.message.config(text=text, fg=DANGER)
        else:
            self.message.config(text=text, fg=SUCCESS)

    # -- turn control -----------------------------------------------------------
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
        color = P0_COLOR if player == 0 else P1_COLOR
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
            self.after(COMPUTER_DELAY_MS, self.play_computer_move)

    def play_computer_move(self):
        row, col = optimal_move(self.engine.sticks)
        self.commit_move(row, col)

    # -- animation --------------------------------------------------------------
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
            delay = CVC_STEP_MS if self.mode == "cvc" else 40
            self.after(delay, step)

        step()

    # -- end of round ------------------------------------------------------------
    def finish_round(self):
        self.status.config(text="Game over")
        if self.mode == "pvc":
            text = (
                "You win! 🎉"
                if self.engine.winner == 0
                else "Computer wins. Try again!"
            )
        elif self.mode == "pvp":
            text = f"Player {self.engine.winner + 1} wins!"
        else:
            text = f"Computer {self.engine.winner + 1} wins!"
        self.set_message(text)
        self.again_btn.pack(pady=(0, 0))


# ---------------------------------------------------------------------------
# Application shell
# ---------------------------------------------------------------------------
class NimApp(Tk):
    def __init__(self):
        super().__init__()
        self.title("Nim Game Version 1.0.0")
        self.geometry(WINDOW_SIZE)
        self.configure(bg=BG)
        self.resizable(False, False)

        self.bind("<Escape>", lambda e: self.show_menu())
        self.bind("b", lambda e: self.show_menu())
        self.iconbitmap(resource_path("assets/images/icon.ico"))
        self.current = None
        self.show_menu()

    def show_menu(self):
        if self.current:
            self.current.destroy()
        self.current = MenuView(self, self.start_game)
        self.current.pack(fill="both", expand=True)

    def start_game(self, mode):
        if self.current:
            self.current.destroy()
        self.current = GameView(self, mode, self.show_menu)
        self.current.pack(fill="both", expand=True)


def main():
    NimApp().mainloop()


if __name__ == "__main__":
    main()
