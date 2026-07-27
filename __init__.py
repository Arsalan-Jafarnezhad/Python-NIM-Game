"""Configuration package.

Import the submodules explicitly (``from config import colors, fonts``)
rather than doing ``from config import *`` — this keeps call sites
self-documenting about where each constant comes from.
"""

from ..config import colors, constants
from ..config import urls
from ..config import fonts

__all__ = ["colors", "constants", "fonts", "urls"]
