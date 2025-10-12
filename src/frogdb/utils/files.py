"""
Author: Louis Goodnews
Date: 2025-10-05
"""

import aiofiles

from pathlib import Path
from typing import Final

from frogdb.utils.constants import loop, LOCK


class FileOpener:
    """
    A class representing a file opener.
    """

    @classmethod
    async def _open(
        cls,
        path: Path,
    ) -> str:
        """
        Open a file.

        Args:
            path (Path): The path to the file.

        Returns:
            str: The content of the file.

        Raises:
            FileNotFoundError: If the file does not exist.
        """

        try:
            # Acquire the lock
            async with LOCK:
                # Open the file
                async with aiofiles.open(
                    file=path,
                    mode="r",
                ) as file:
                    # Return the content of the file
                    return await file.read()
        except FileNotFoundError as fne:
            # Re-raise the exception
            raise FileNotFoundError(f"File not found: {str(path)}") from fne

    @classmethod
    def open(
        cls,
        path: Path,
    ) -> str:
        """
        Open a file.

        Args:
            path (Path): The path to the file.

        Returns:
            str: The content of the file.

        Raises:
            FileNotFoundError: If the file does not exist.
        """

        try:
            # Run the _open method in an async context
            return loop().run_until_complete(future=cls._open(path))
        except FileNotFoundError as fne:
            # Re-raise the exception
            raise fne


class FileSaver:
    """
    A class representing a file saver.
    """

    @classmethod
    async def _save(
        cls,
        path: Path,
        content: str,
    ) -> None:
        """
        Save a file.

        Args:
            path (Path): The path to the file.
            content (str): The content of the file.

        Returns:
            None

        Raises:
            FileNotFoundError: If the file does not exist.
        """

        try:
            # Acquire the lock
            async with LOCK:
                # Open the file
                async with aiofiles.open(
                    file=path,
                    mode="w",
                ) as file:
                    # Write the content of the file
                    await file.write(content)
        except FileNotFoundError as fne:
            # Re-raise the exception
            raise FileNotFoundError(f"File not found: {str(path)}") from fne

    @classmethod
    def save(
        cls,
        path: Path,
        content: str,
    ) -> None:
        """
        Save a file.

        Args:
            path (Path): The path to the file.
            content (str): The content of the file.

        Returns:
            None

        Raises:
            FileNotFoundError: If the file does not exist.
        """

        try:
            # Run the _save method in an async context
            loop().run_until_complete(future=cls._save(path, content))
        except FileNotFoundError as fne:
            # Re-raise the exception
            raise fne


__all___: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
