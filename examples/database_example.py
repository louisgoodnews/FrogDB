"""
Example showcasing the frogdb.core.database module.

- Create a Database via DatabaseFactory
- Create Tables via TableFactory and insert into the Database
- Update and remove entries by index
- Save the Database to disk and load it back from JSON
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from frogdb.core.database import Database, DatabaseFactory
from frogdb.core.table import Table, TableFactory


def print_db_state(title: str, db: Database) -> None:
    print(f"\n=== {title} ===")
    print(db)
    print(f"total: {db.total}")
    print(f"values (indices): {db.values}")


def load_database_from_json(path: Path) -> Database:
    """
    Load a Database from a JSON file by reconstructing with DatabaseFactory.

    Note: There is no DatabaseLoader yet, so we parse the JSON and feed
    accepted fields back into DatabaseFactory.create().
    """
    with path.open("r") as f:
        payload: dict[str, Any] = json.load(f)

    # Expected shape from Database.to_dict()
    data = payload.get("data", {})
    name = payload.get("name", "loaded-db")
    meta = payload.get("metadata", {})
    db_path = Path(payload.get("path", path.parent))

    # Reconstruct
    return DatabaseFactory.create(name=name, path=db_path, data=data, metadata=meta)


def main() -> None:
    # Save JSON next to this script in examples/
    save_dir: Path = Path(__file__).parent

    # 1) Create a new Database named "app"
    db: Database = DatabaseFactory.create(
        name="app",
        path=save_dir,
        metadata={"owner": "example"},
    )
    print_db_state("Newly created database", db)

    # 2) Create Tables and insert into Database
    users: Table = TableFactory.create(
        name="users",
        path=save_dir,
        definition={"schema": {"name": "str", "age": "int"}},
        metadata={"owner": "example"},
    )
    products: Table = TableFactory.create(
        name="products",
        path=save_dir,
        definition={"schema": {"sku": "str", "price": "float"}},
        metadata={"owner": "example"},
    )

    idx_users: str = db.insert(users)
    idx_products: str = db.insert(products)

    print_db_state("After inserts", db)
    print(f"users index: {idx_users}, products index: {idx_products}")

    # 3) Update an entry by index with a new Table (e.g., renamed)
    users_v2: Table = TableFactory.create(name="users_v2", path=save_dir)
    db.update(idx_users, users_v2)
    print_db_state("After update", db)

    # 4) Remove an entry by index (does not return the Table)
    db.remove(idx_products)
    print_db_state("After remove", db)

    # 5) Persist to disk
    db.save()
    print(f"Saved database to: {db.filepath}")

    # 6) Load back from disk (reconstruct via factory)
    loaded_db: Database = load_database_from_json(db.filepath)
    print_db_state("Loaded from disk", loaded_db)


if __name__ == "__main__":
    main()
