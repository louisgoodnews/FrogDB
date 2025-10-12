"""
Author: Louis Goodnews
Date: 2025-10-05
"""

from typing import Final

from pathlib import Path

from frogdb.utils.files import FileOpener, FileSaver


def open_file(
    path: Path,
) -> str:
    """
    Open a file.

    Args:
        path (Path): The path to the file.

    Returns:
        str: The content of the file.
    """
    return FileOpener.open(path=path)


def save_file(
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
    """
    FileSaver.save(
        content=content,
        path=path,
    )


__all__: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
