"""
Author: Louis Goodnews
Date: 2025-10-05
"""

from typing import Final, Literal

from .core.core import FrogDB
from .core.database import Database, DatabaseBuilder, DatabaseFactory
from .core.table import Table, TableBuilder, TableFactory


__all__: Final[list[str]] = [
    "Database",
    "DatabaseBuilder",
    "DatabaseFactory",
    "FrogDB",
    "Table",
    "TableBuilder",
    "TableFactory",
]

__version__: Final[Literal["0.1.0"]] = "0.1.0"
