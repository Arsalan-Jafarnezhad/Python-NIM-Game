"""Filesystem/resource helpers shared by the whole app.

Handles locating bundled assets both when run from source and when frozen
into a single executable by PyInstaller, plus safe icon loading that never
crashes the app if Pillow or an asset file is missing.
"""

import sys
from pathlib import Path

from tkinter import PhotoImage

try:
    from PIL import Image, ImageTk

    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


def resource_path(relative_path):
    """Resolve a path that works both in source and in a PyInstaller build."""
    try:
        base_path = Path(sys._MEIPASS)
    except AttributeError:
        base_path = Path(__file__).parent
    return base_path / relative_path


def load_icon(path, size):
    """Load and resize an icon safely.

    Returns None if the file or Pillow is unavailable, so callers can fall
    back to a text badge instead of crashing.
    """
    try:
        if PIL_AVAILABLE:
            img = Image.open(path).convert("RGBA")
            img = img.resize((size, size), Image.LANCZOS)
            return ImageTk.PhotoImage(img)

        # No PIL: PhotoImage only supports integer zoom/subsample, so we
        # approximate the requested size.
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
