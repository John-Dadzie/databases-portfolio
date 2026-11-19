# Module 6b — Engine evidence

Author: John Dadzie

## Bench 1 — JSON metadata

### Run details

Record the SQLite version and complete output produced by:

```powershell
uv run python Module06b\json_bench.py
```

### Observations

- Valid JSON rows were inserted.
- Invalid JSON was rejected by `CHECK (json_valid(meta))`.
- `json_extract`, `->>`, and `json_each` returned the expected values.
- The `json_extract` expression index should support exact `json_extract`
  predicates.
- `meta ->> '$.vendor'` is a different expression from the indexed
  `json_extract(meta, '$.vendor')`; use a matching index if `->>` is used.

Output from the measured run:

```text
SQLite version: 3.53.1
json_extract expression plan:
SEARCH device USING INDEX ix_device_vendor (<expr>=?)
same ->> expression before matching index plan:
SCAN device
same ->> expression after matching index:
SEARCH device USING INDEX ix_device_vendor_arrow (<expr>=?)
```

**Conclusion:** Flexible JSON does not mean unstructured or uncontrolled data.
JSON validation and a correctly matched expression index still form part of a
documented schema.

## Bench 2 — key-value state

### Measured results

Run `kv_compare.py` and enter all measured values:

```text
shelve set=91.774s
shelve get=0.882s
sqlite set=0.186s
sqlite get=4.628s
SQLite city:2 count=12500
```

### Interpretation

- Which engine won writes?
- Which engine won point reads?
- What capability does SQLite provide that Shelve does not?
- Which engine fits the dashboard's known access pattern?

Do not generalize the four timings beyond this runtime and machine.

## Bench 3 — PostgreSQL server

After the supervised pgweb exercise, replace these prompts with observations
from the live session:

1. First working SQL or successful connection:
2. What did the second writer do while the first transaction remained open?
3. What happened after the first transaction committed?
4. Which network, client, credential, or server detail became visible?

Record connection requirements and operational concerns, but never passwords,
tokens, screenshots of credentials, or private host details.

**Failure observation:** state only failures that were actually tested.

## Bench 4 — defence

- Unmeasured assumption challenged:
- Neighbouring-pod challenge:
- My response:
- Changed decision and reason:
- If only one engine were allowed:
