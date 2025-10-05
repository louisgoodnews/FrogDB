# FrogDB

A lightweight, embeddable Python database library. FrogDB aims to provide a simple developer experience with a clear path from in-memory experimentation to durable, indexed storage with an ORM and query builder.

> Status: Early development (version `0.1.0`). APIs may change.

---

## Features (Planned and Ongoing)
- **Core**: Simple `FrogDB` instance wrapping a `Database` with `Table` management.
- **Querying & Filtering**: Rich operators, boolean logic, projections, sorting, pagination.
- **Indexes**: B-Tree (range), Hash (equality), Inverted (text), compound, TTL.
- **Transactions**: Optimistic concurrency control, WAL-backed durability.
- **ORM**: Typed fields, validation, relationships, query builder, migrations.
- **Tooling**: CLI, admin UI (optional), explain plans, metrics, logging.

See `NEXT_STEPS.md` for the detailed roadmap and milestones.

---

## Installation

Local editable install for development:

```bash
git clone https://github.com/louisgoodnews/FrogDB.git
cd FrogDB
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

> Dependencies are managed via `requirements.txt`. The project exposes its version via `src/frogdb/__init__.py`.

---

## Quickstart

Create a database instance using `FrogDB`:

```python
from frogdb import FrogDB

# Create an in-memory (or path-backed) database instance
# name is required; an optional pathlib.Path can be provided for persistence

db = FrogDB(name="example-db")

# Access the underlying Database if needed
underlying = db.database

# Future steps (see NEXT_STEPS.md):
# - Create/open tables
# - Insert/query documents or rows
# - Define ORM models and perform typed queries
```

> Exported symbols (via `frogdb/__init__.py`): `FrogDB`, `Database`, `DatabaseBuilder`, `DatabaseFactory`, `Table`, `TableBuilder`, `TableFactory`.

---

## Project Structure

```
FrogDB/
├─ src/
│  └─ frogdb/
│     ├─ __init__.py            # Exposes public API and __version__ (0.1.0)
│     ├─ core/
│     │  ├─ core.py             # FrogDB wrapper class
│     │  ├─ database.py         # Database implementation and factory
│     │  └─ table.py            # Table implementation and factory
│     ├─ debug.py               # Debug entrypoint (WIP)
│     └─ main.py                # Library main (WIP)
├─ tests/                       # Tests (WIP)
├─ docs/                        # Sphinx docs scaffolding (WIP)
├─ NEXT_STEPS.md                # Roadmap and milestones
├─ LICENSE                      # MIT License
├─ requirements.txt             # Runtime/dev dependencies
└─ setup.py / pyproject.toml    # Packaging (WIP)
```

---

## Roadmap

A living roadmap is maintained in `NEXT_STEPS.md`. Highlights:
- Core query/filter operators and boolean logic
- Type-aware comparisons and null semantics
- Sort, pagination, aggregations, and query planning (`EXPLAIN`)
- ORM with fields, validators, relationships, and migrations
- Index types and maintenance
- Transactions and durability
- Tooling, observability, and benchmarks

---

## Development

- **Environment**: Use a virtual environment (`.venv`) and install in editable mode.
- **Checks/Formatting**: Consider adding tools such as `ruff`/`black`/`mypy` (config scaffolding may be added later).
- **Tests**: Place tests under `tests/`. Run your preferred Python test runner.
- **Docs**: Sphinx scaffolding exists in `docs/` and can be expanded as APIs stabilize.

---

## Contributing

Contributions are welcome! Please see:
- `CONTRIBUTING.md`
- `CODE_OF_CONDUCT.md`
- `ISSUE_TEMPLATE.md`

Before submitting a PR:
- **Scope clearly** and reference any relevant items from `NEXT_STEPS.md`.
- **Add tests** for new functionality.
- **Document** public APIs in docstrings.

---

## License

This project is licensed under the MIT License. See `LICENSE` for details.

---

## Acknowledgements

- Initial design and implementation by Louis Goodnews.
- Thanks to the open-source community for inspiration and best practices.

