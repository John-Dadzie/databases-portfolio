# Module 5 — Normalization vs. denormalization

[← Portfolio](../README.md) |
[Official Module 5](../professor%20modules/modules/05-normalization-vs-denormalization.md)

Author: John Dadzie

## Portfolio overview

This module compares a normalized operational design with a denormalized
reporting read model using a reproducible 200,000-row dataset. I documented
the functional-dependency assumptions, candidate key, ER designs, and
update/insert/delete anomalies before comparing both designs. They returned
the same grouped results, while the documented site update touched one
normalized row versus 4,000 report rows. My recommendation is to keep
operational facts normalized and refresh the report copy as a derived view,
checking its row count and price-sum checksum before publication. See
[memo.md](memo.md) and [Reflection 05](../Reflections/ref05.md).

## Evidence map

| Requirement | Evidence |
|---|---|
| 200,000-row source and 3NF decomposition | [setup.sql](setup.sql) |
| Functional dependencies, ER sketches, and anomalies | [normalization-notes.md](normalization-notes.md) |
| Denormalized report DDL | [report-ddl.sql](report-ddl.sql) |
| Benchmark, row counts, storage, and query plans | [benchmark.py](benchmark.py), [benchmark-output.txt](benchmark-output.txt) |
| Recommendation and freshness strategy | [memo.md](memo.md) |
| Harvest curiosities and sources | [harvest.md](harvest.md) |
| Reflection | [ref05.md](../Reflections/ref05.md) |

## Reproduce

Run from the repository root:

```powershell
uv run python Module05\benchmark.py
```

The generated `normalize.db` is ignored by Git. The SQL, Python, captured
results, and written interpretation are the submission evidence.
