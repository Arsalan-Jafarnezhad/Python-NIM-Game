"""Small reusable widgets shared across screens."""

from tkinter import Frame, Label

from config import fonts
from config import colors


def soft_button(parent, text, command, subtitle=None):
    """A rounded-feeling, softer card-style button used for primary actions.

    Clicking anywhere on the card (title, subtitle, or padding) triggers
    `command`; hovering lightens the whole card for clear affordance.
    """
    card = Frame(parent, bg=colors.PANEL_SOFT, highlightthickness=1, highlightbackground=colors.BORDER)

    inner = Frame(card, bg=colors.PANEL_SOFT, cursor="hand2")
    inner.pack(fill="both", expand=True, padx=24, pady=16)

    title = Label(
        inner, text=text, font=fonts.FONT_CARD_TITLE, bg=colors.PANEL_SOFT, fg=colors.TEXT, pady=0,
    )

    sub_label = None
    if subtitle:
        card.configure(width=420, height=90)
        title.configure(anchor="w")
        title.pack(fill="both")
        sub_label = Label(
            inner, text=subtitle, font=fonts.FONT_CARD_SUBTITLE, bg=colors.PANEL_SOFT,
            fg=colors.SUBTEXT, anchor="w",
        )
        sub_label.pack(fill="both", pady=(6, 0))
    else:
        card.configure(width=420, height=60)
        title.configure(anchor="center")
        title.pack(fill="both")

    def on_enter(_event):
        card.config(bg=colors.ACCENT_SOFT, highlightbackground=colors.ACCENT)
        title.config(bg=colors.ACCENT_SOFT)
        if sub_label:
            sub_label.config(bg=colors.ACCENT_SOFT)

    def on_leave(_event):
        card.config(bg=colors.PANEL_SOFT, highlightbackground=colors.BORDER)
        title.config(bg=colors.PANEL_SOFT)
        if sub_label:
            sub_label.config(bg=colors.PANEL_SOFT)

    for widget in (card, inner, title, sub_label):
        if widget is None:
            continue
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)
        widget.bind("<Button-1>", lambda _event: command())

    card.pack_propagate(False)
    return card
