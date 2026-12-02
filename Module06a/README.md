# Module 6a — The Analytical Engine

[← Portfolio](../README.md)

Author: John Dadzie

[Official Module 6a](../professor%20modules/modules/06a-duckdb-analytical-engine.md)

## Portfolio overview

I compared SQLite with a DuckDB query over a Parquet copy of two million
historical rows. Row counts and price-sum checksums matched after conversion.
In the recorded interleaved benchmark, DuckDB was 115.6 times faster for the
dashboard aggregate and 32.0 times faster for the monthly query; the boundary
test also showed SQLite was better for repeated single-row writes and point
lookups. These results support keeping SQLite as the operational store and
using DuckDB/Parquet as a verified analytical copy, not treating either
engine as universally faster. Full results and the refresh decision are in
[duckdb-notes.md](duckdb-notes.md) and [memo.md](memo.md). The reflection is
[Reflection 06a](../Reflections/ref06a.md).

Run from the repository root:

```powershell
uv run python Module06a\prepare.py
uv run python Module06a\to_parquet.py
uv run python Module06a\race.py
uv run python Module06a\plan.py
uv run python Module06a\boundary.py
uv run python Module06a\refresh.py --check
```
