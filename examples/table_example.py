"""
Example showcasing the frogdb.core.table module.

- Create a Table via TableFactory
- Insert, get, update, remove/pop entries
- Save to disk and load back via TableLoader
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from frogdb.core.table import Table, TableFactory, TableLoader


def print_state(title: str, table: Table) -> None:
    print(f"\n=== {title} ===")
    print(table)
    print(f"total: {table.total}")
    print(f"values (indices): {table.values}")


def main() -> None:
    # Save the table JSON file in the examples/ directory
    save_dir: Path = Path(__file__).parent

    # 1) Create a new table named "users"
    users: Table = TableFactory.create(
        name="users",
        path=save_dir,
        definition={"schema": {"name": "str", "age": "int"}},
        metadata={"owner": "example"},
    )

    print_state("Newly created table", users)

    # 2) Insert a few entries (indices are assigned as strings: "0", "1", ...)
    idx_alice: str = users.insert({"name": "Alice", "age": 30})
    idx_bob: str = users.insert({"name": "Bob", "age": 25})
    idx_carla: str = users.insert({"name": "Carla", "age": 28})

    print_state("After inserts", users)

    # 3) Read entries by index
    alice: dict[str, Any] | None = users.get(idx_alice)
    print(f"Alice @ {idx_alice}: {alice}")

    # 4) Update an entry by index
    users.update(idx_bob, age=26)
    print(f"Bob (updated) @ {idx_bob}: {users.get(idx_bob)}")

    # 5) Remove (pop) an entry, which decrements total
    removed: dict[str, Any] | None = users.pop(idx_carla)
    print(f"Removed {idx_carla}: {removed}")

    print_state("After update and pop", users)

    # 6) Persist to disk
    users.save()
    print(f"Saved table to: {users.filepath}")

    # 7) Load back from disk
    loaded: Table = TableLoader.load(users.filepath)
    print_state("Loaded from disk", loaded)


if __name__ == "__main__":
    main()
