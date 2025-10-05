"""
Author: Louis Goodnews
Date: 2025-10-05
"""

import sys

from pathlib import Path
from typing import Final, Literal


# ---- Constants ----


# ---- Paths ----

CWD: Final[Path] = Path.cwd()

HOME: Final[Path] = Path.home()


# ---- Platform ----

PLATFORM: Final[Literal["darwin", "linux", "windows"]] = sys.platform


# ---- Exports ----

# Auto-export all non-private names
__all__: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
