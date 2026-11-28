# Module 6b — Polyglot persistence

Author: John Dadzie

This module compares SQLite JSON storage, local key-value state, and a shared
PostgreSQL server. It also turns the measured results into an engine decision.

## Evidence map

| Requirement | Evidence |
|---|---|
| JSON metadata and expression-index plans | [json_bench.py](json_bench.py) |
| Shelve versus SQLite timings | [kv_compare.py](kv_compare.py) |
| ACID, BASE, and CAP definitions | [concepts.md](concepts.md) |
| Bench notes and PostgreSQL observations | [engine-notes.md](engine-notes.md) |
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
Complete the three server observations and the second-writer transaction test
before filling in the engine decision.

## Outstanding evidence

Earlier written notes report a successful connection and query, but the
second-writer test, an observed server-stop failure, and a live peer defence
are not evidenced here.
The author reported that the portal was closed before the two-writer test could
be completed. Record those outcomes in [engine-notes.md](engine-notes.md) after
they have actually been observed; do not add credentials or infer outcomes
from the SQL.
