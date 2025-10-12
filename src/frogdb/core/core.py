"""
Author: Louis Goodnews
Date: 2025-10-05
"""

from pathlib import Path
from typing import Final, Optional

from frogdb.core.database import Database, DatabaseFactory
from frogdb.core.table import Table, TableFactory


class FrogDB:
    """
    The main class of the FrogDB library.
    Represents a FrogDB instance.
    """

    def __init__(
        self,
        name: str,
        path: Optional[Path] = None,
    ) -> None:
        """
        Initialize a new FrogDB instance.

        Args:
            name (str): The name of the database.
            path (Optional[Path], optional): The path to the database file. Defaults to None.

        Returns:
            None
        """

        # Initialize the database
        self._database: Database = DatabaseFactory.create(
            name=name,
            path=path,
        )

        # Initialize the tables dictionary
        self._tables: dict[str, Table] = {}

    @property
    def database(self) -> Database:
        """
        Return the database of the FrogDB instance.

        Returns:
            Database: The database of the FrogDB instance.
        """

        return self._database


__all___: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
