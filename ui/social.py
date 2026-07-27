"""Top-right social-links badge, reused on every screen."""

from tkinter import Frame, Label, Button, messagebox
from webbrowser import open_new_tab

from config import urls
from config import colors
from config import fonts
from ui.icons import get_icon


class SocialBar(Frame):
    """A bordered pill with a "Follow" label and three link buttons."""

    _LINKS = (
        ("github", "GH", urls.GITHUB_URL),
        ("telegram", "TG", urls.TELEGRAM_URL),
        ("linkedin", "in", urls.LINKEDIN_URL),
    )

    def __init__(self, parent):
        super().__init__(parent, bg=colors.BG)

        badge = Frame(self, bg=colors.PANEL, highlightthickness=1, highlightbackground=colors.BORDER)
        badge.pack()

        Label(
            badge, text="Follow", font=fonts.FONT_BADGE_LABEL, bg=colors.PANEL, fg=colors.ACCENT_HOVER,
        ).pack(side="left", padx=(14, 10), pady=10)

        for name, fallback_text, url in self._LINKS:
            self._make_link(badge, get_icon(name), fallback_text, url)

        Frame(badge, bg=colors.PANEL, width=8).pack(side="left")  # right padding

    def _make_link(self, parent, icon, fallback_text, url):
        common = dict(
            command=lambda: self._open(url), bg=colors.PANEL, activebackground=colors.ACCENT_SOFT,
            bd=0, relief="flat", cursor="hand2", highlightthickness=0,
        )
        if icon is not None:
            btn = Button(parent, image=icon, **common)
            btn.image = icon  # keep a reference so it isn't garbage collected
        else:
            btn = Button(parent, text=fallback_text, fg=colors.TEXT, font=fonts.FONT_BADGE_ICON_FALLBACK, width=3, **common)

        btn.pack(side="left", padx=4, pady=10)
        btn.bind("<Enter>", lambda e: btn.config(bg=colors.ACCENT_SOFT))
        btn.bind("<Leave>", lambda e: btn.config(bg=colors.PANEL))
        return btn

    @staticmethod
    def _open(url):
        try:
            open_new_tab(url)
        except Exception:
            messagebox.showerror("Could Not Open Link", f"Unable to open:\n{url}")
