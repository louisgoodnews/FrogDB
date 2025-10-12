"""
Author: Louis Goodnews
Date: 2025-10-05
"""

import asyncio

from typing import Final, Optional


# ---- Constants ----

LOCK: Final[asyncio.Lock] = asyncio.Lock()

LOOP: Optional[asyncio.AbstractEventLoop] = None


def loop() -> asyncio.AbstractEventLoop:
    """
    Return the event loop.

    Returns:
        asyncio.AbstractEventLoop: The event loop.
    """

    # Declare the global variable
    global LOOP

    # Check if the event loop is initialized
    if LOOP is not None:
        # Return the event loop
        return LOOP

    try:
        # Initialize the event loop
        LOOP = asyncio.get_event_loop()
    except RuntimeError:
        # Initialize the event loop
        LOOP = asyncio.new_event_loop()

    # Return the event loop
    return LOOP


__all__: Final[list[str]] = [name for name in globals() if not name.startswith("_")]
