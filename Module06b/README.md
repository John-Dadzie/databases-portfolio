# Module 6b — Polyglot persistence

Author: John Dadzie

[← Portfolio](../README.md) |
[Official Module 6b](../professor%20modules/modules/06b-polyglot-persistence.md)

## Portfolio overview

This module compares SQLite JSON storage, local key-value state, and a shared
PostgreSQL server, then uses measured workload needs to make engine choices.
The evidence supports SQLite for JSON and mixed session-state operations in
the tested workload, and DuckDB over Parquet for large historical aggregates
(see [Module 6a](../Module06a/README.md)). PostgreSQL is the appropriate
candidate when clients must coordinate over a network, but the available
screenshots show successful queries and a sequential update only; they do not
prove concurrent-writer behavior. The [decision record](decision-record.md)
states those limits and the tests still outstanding. See
[Reflection 06b](../Reflections/ref06b.md) for the personal review.

## Evidence map

| Requirement | Evidence |
|---|---|
| JSON metadata and expression-index plans | [json_bench.py](json_bench.py) |
| Shelve versus SQLite timings | [kv_compare.py](kv_compare.py) |
| ACID, BASE, and CAP definitions | [concepts.md](concepts.md) |
| Bench notes and PostgreSQL observations | [engine-notes.md](engine-notes.md) |
| Captured JSON and PostgreSQL results | Screenshots below |
| PostgreSQL server setup and security | [POSTGRESQL-SERVER.md](POSTGRESQL-SERVER.md) |
| Server concurrency exercise | [server-bench.sql](server-bench.sql) |
| Final one-page workload decision | [decision-record.md](decision-record.md) |
| Personal reflection | [../Reflections/ref06b.md](../Reflections/ref06b.md) |

## Run the local benches

Run these commands from the repository root:

```powershell
uv run python Module06b\json_bench.py
uv run python Module06b\kv_compare.py
```

The scripts create `polyglot.db`, `sessions.db`, and generated Shelve files.
Generated databases and Shelve files are ignored by Git. Record the real output
and plans in [engine-notes.md](engine-notes.md); do not substitute example
numbers.

## PostgreSQL server bench

Open [POSTGRESQL-SERVER.md](POSTGRESQL-SERVER.md), follow the instructor-provided
connection details, and run [server-bench.sql](server-bench.sql) in pgweb.
Never place Basic Auth credentials or database passwords in the repository.
The November 19 screenshots in [evidence/](evidence/) show the browser SQL
session, a two-row result, and `machine_id = 1` with `parts_produced = 3`.
They establish successful server queries and an update, not concurrent
transaction behavior.

### Screenshot evidence

| Screenshot | What it supports |
|---|---|
| [JSON benchmark output](evidence/json-bench-output.png) | JSON path extraction, `json_each`, and the `SEARCH` versus `SCAN` query plans. |
| [Initial PostgreSQL table](evidence/pgweb-machine-before.png) | Browser-based access and the initial `machine` row. |
| [PostgreSQL insert result](evidence/pgweb-machine-insert.png) | The second row was inserted; the result shows both machines. |
| [Update query attempt](evidence/pgweb-update-attempt.png) | The SQL entered for the sequential counter update. |
| [Incomplete query error](evidence/pgweb-query-error.png) | PostgreSQL rejected an incomplete `SELECT *` statement. |
| [PostgreSQL table result](evidence/pgweb-machine-results.png) | Both rows are present; machine 1 shows `parts_produced = 3`. |
| [Filtered PostgreSQL result](evidence/pgweb-machine-verified.png) | A follow-up query confirms machine 1 has `parts_produced = 3`. |

## Outstanding evidence

The two-writer transaction test, an observed server-stop failure, and a live
peer defence remain outstanding. The November 28 review screenshots also show
the server test as “not run” and the peer defence as “not held”; they are not
completion evidence. Record any future outcomes in [engine-notes.md](engine-notes.md)
only after they have actually been observed. Do not add credentials or infer
concurrency behavior from the sequential SQL screenshots.
