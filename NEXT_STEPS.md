# FrogDB Next Steps

This document outlines the near-term roadmap. Focus areas include filtering, querying, and an ORM with typed fields, followed by indexing, transactions, and developer ergonomics.

## Core Query and Filtering
- **Filter operators**: `=`, `!=`, `>`, `>=`, `<`, `<=`, `IN`, `NOT IN`, `BETWEEN`, `EXISTS`, `CONTAINS` (arrays, strings), `STARTS_WITH`, `ENDS_WITH`.
- **Boolean logic**: nested `AND`/`OR`/`NOT` with parentheses; normalize to CNF/DNF internally as needed.
- **Null semantics**: tri-state logic for `NULL` comparisons and existence checks.
- **Type-aware comparison**: numeric vs lexicographic, datetime ordering, locale-insensitive string compares by default.
- **Projections**: select subset of fields, aliasing, computed projections.
- **Sorting & pagination**: multi-key sort, stable, `limit`/`offset` and cursor-based pagination.
- **Aggregations**: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY` with optional `HAVING`.
- **Full-text (phase 2)**: tokenization, stop-words, scoring, and inverted index.
- **Query planning**: simple cost-based index selection; `EXPLAIN` to show chosen plan.

## ORM with Fields
- **Model base**: `Model` with `id` field, `save()`, `delete()`, `refresh()`, `from_dict()`, `to_dict()`.
- **Field types**: `StringField`, `IntField`, `FloatField`, `BoolField`, `DateTimeField`, `UUIDField`, `JSONField`, `BytesField`, `EnumField`, `AutoField`.
- **Relationships**: `ForeignKey`, `OneToOne`, `OneToMany`, `ManyToMany` with lazy/eager loading toggles.
- **Validation**: per-field validators, model-level `clean()`; default values, `required`, `unique`, `nullable`, `choices`, `max_length`, `regex`.
- **Index hints**: field options `index=True`, `unique=True`, `compound_index=[...]` (declared at `Meta`).
- **Query builder**: fluent API `User.objects.filter(name__startswith="A").order_by("-created_at").limit(50)`.
- **Migrations**: schema diffing, forward/backward migration steps; auto-generate migration files.
- **Serialization**: Pydantic/dataclass adapters for typing and validation interop.

## Indexing and Storage
- **Index types**: B-Tree (range), Hash (equality), Inverted (text), Compound (multi-field), TTL index.
- **Maintenance**: background index build, online rebuild, statistics collection.
- **On-disk layout**: append-only segments with compaction; write-ahead log (WAL); checksums.
- **Compression**: optional per-segment compression; dictionary compression for strings.
- **Memory**: page cache, memory-mapped IO for large datasets.

## Transactions and Concurrency
- **Isolation**: optimistic concurrency control (OCC) with version stamps; snapshot reads.
- **Atomicity**: WAL + fsync strategy; batched writes for `transaction()` context.
- **Consistency**: validation and constraint checks at commit.
- **Durability**: configurable sync policy (always/periodic/never for dev).

## API Surface (Python)
- **Low-level**: `db.insert(collection, doc)`, `db.find(collection, filter, projection=None, sort=None, limit=None)`, `db.update(...)`, `db.delete(...)`.
- **Query builder**: chainable expressions and operators; serializes to an execution plan.
- **ORM**: `Model.objects` manager supporting `get`, `filter`, `create`, `update`, `delete`, `count`, `aggregate`.
- **Explain & metrics**: `result.explain`, timing, scanned docs vs matched docs, used indexes.

## CLI and Tooling
- **CLI**: `frogdb` commands for `create-db`, `migrate`, `shell`, `inspect`, `explain`, `backup/restore`.
- **Admin UI (optional)**: simple web UI for collections, indexes, queries, and metrics.

## Observability and Debugging
- **Logging**: structured logs for query lifecycle, index usage, compaction events.
- **Tracing**: spans for parse → plan → execute; integrate with OpenTelemetry optionally.
- **Metrics**: counters and histograms for QPS, latency, cache hit rate, compaction time.

## Performance and Benchmarks
- **Bench suite**: micro-bench for filters, sorts, aggregations; macro workloads (read-heavy, write-heavy, mixed).
- **Data generators**: reproducible fixtures for varying cardinality and skew.
- **Regression gates**: prevent perf regressions in CI via thresholds.

## Testing
- **Unit tests**: parser, planner, executor, index operations, WAL replay, ORM validators.
- **Property tests**: idempotence, commutativity where applicable, snapshot isolation correctness.
- **Fuzzing**: random query generation to stress parser and executor.

## Documentation
- **Guides**: getting started, modeling data, querying, indexing, migrations, transactions.
- **Reference**: field options, operators, query builder API, CLI commands.
- **Examples**: end-to-end examples with sample datasets.

## Milestones
- **M1 — Minimal Query/Filter**
  - Equality/inequality, boolean logic, projections, sorting, limit/offset.
  - Basic Python API and in-memory execution; simple B-Tree index.
- **M2 — ORM + Indexing**
  - Model/Field system with validation, unique/index options, query builder.
  - Compound indexes, `EXPLAIN`, metrics.
- **M3 — Transactions + Migrations**
  - OCC transactions, WAL, basic migrations and schema diffing.
- **M4 — Aggregations & Advanced Filters**
  - Grouping/aggregations, text search (inverted index), cursor pagination.
- **M5 — Tooling & Docs**
  - CLI, admin tools, full documentation, benchmark suite in CI.

## Open Questions / Decisions
- **Schema vs schemaless**: strict models by default with optional schemaless collections?
- **Joins**: keep denormalized with references, or add limited join support in planner?
- **Type system**: leverage Python typing with Pydantic/dataclasses, or custom validators only?
- **Durability defaults**: safe-by-default vs tunable for dev.

---
Track quick design notes in `src/frogdb/` alongside modules (e.g., `debug.py`) and keep this roadmap updated as features land.

