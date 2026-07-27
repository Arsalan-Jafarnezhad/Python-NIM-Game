"""Lazy, cached loading of the social-media icons.

Icons are loaded once on first use and reused everywhere `SocialBar` is
mounted, instead of re-reading the files from disk on every screen.
"""

from config import constants
from resources import load_icon, resource_path

_ASSET_DIR = "assets/images"
_cache = {}


def get_icon(name):
    """Return the cached PhotoImage for `name` (e.g. "github"), or None."""
    if name not in _cache:
        _cache[name] = load_icon(resource_path(f"{_ASSET_DIR}/{name}.png"), constants.ICON_SIZE)
    return _cache[name]


def get_app_icon_path():
    return resource_path(f"{_ASSET_DIR}/icon.ico")
