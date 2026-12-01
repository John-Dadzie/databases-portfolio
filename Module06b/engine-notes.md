# Module 6b — Engine evidence

Author: John Dadzie

## Bench 1 — JSON metadata

Command:

```powershell
uv run python Module06b\json_bench.py
```

The local rerun used SQLite 3.53.1. `json_extract`, `->>`, and `json_each`
returned the expected values, and invalid JSON was rejected by
`CHECK (json_valid(meta))`.

```text
invalid JSON rejected: CHECK constraint failed: json_valid(meta)
json_extract expression result: [('cnc-02',)]
same ->> expression before matching index result: [('cnc-02',)]
```

The matching expression index was used:

```text
json_extract expression plan:
SEARCH device USING INDEX ix_device_vendor (<expr>=?)
```

The equivalent-looking arrow expression initially scanned the table:

```text
same ->> expression before matching index plan:
SCAN device
```

After adding an index on the exact arrow expression, SQLite used it:

```text
same arrow query after matching index:
SEARCH device USING INDEX ix_device_vendor_arrow (<expr>=?)
```

**Conclusion:** JSON is flexible, but it is still governed by a contract.
Validation protects the stored shape and an expression index only helps when
the query uses the matching expression.

## Bench 2 — key-value session state

The measured run processed 50,000 entries:

```text
shelve set=161.027s get=0.559s
sqlite set=0.158s get=4.163s
SQLite cross-session query: 12500
```

SQLite won bulk writes in this run, while Shelve won the repeated point-read
loop. SQLite also answered a cross-session filter with SQL, without loading
every key into application code. These are fresh results from this machine;
timings depend on the runtime, storage and Shelve backend and are not universal
performance claims.

For the dashboard workload, SQLite is the stronger choice when sessions must
be filtered or aggregated. Shelve remains reasonable for a deliberately simple
get/set-only store.

## Bench 3 — PostgreSQL server

The November 19 pgweb screenshots are preserved in [evidence/](evidence/).
They show the browser connection and `machine` table, an insert that leaves
two rows, and a later update/query result:

```text
machine_id=2, site=bielefeld, parts_produced=0
machine_id=1, parts_produced=3
```

The final screenshot separately selects `machine_id` and `parts_produced` for
row 1 and confirms the value `3`. One earlier query attempt failed with
`SELECT * with no tables specified`; a later complete query shows the result.
These screenshots demonstrate successful browser-based PostgreSQL queries and
a sequential update. They do **not** show `INSERT ... ON CONFLICT`, two
simultaneous writers, or a transaction held open in another tab.

The November 28 evidence-review screenshots mark the server test “not run” and
the peer defence “not held”. The portal was reported closed before the
two-writer test could be completed. Credentials are not recorded.

Never record passwords, tokens, credential screenshots, or private host details.
Do not describe a server failure unless it was actually tested.

### What the screenshots establish

- **Easier:** the database could be queried and updated through a browser SQL
  interface without a local PostgreSQL client.
- **Harder:** one attempted query was incomplete and PostgreSQL rejected it;
  the later screenshot shows a complete query and its result.
- **Server-specific failure mode:** not observed. The server-stop test remains
  outstanding, so no availability outcome is claimed.

### Server test still to complete

The required two-writer transaction test and server-stop observation have not
been run or recorded in this portfolio. After the test, record only the
observed behavior:

- Second writer's result while the first transaction is open:
- Final row after the first transaction commits:
- What became unavailable when the instructor stopped the server:
- One server operation that was easier than with an embedded database:
- One server-specific complication observed:

The author reports that the pgweb portal was closed before the two-writer test
could be completed. A wait was also reported during server use, but the
operation and cause were not recorded, so it is not treated as concurrency
evidence.

Do not include connection credentials or infer results from documentation.

## Bench 4 — defence

### Evidence review

The self-review question is whether Shelve's faster repeated point-read loop
should decide the dashboard design. SQLite completed the bulk write faster and
returned the cross-session count of 12,500 with SQL. That supports SQLite for
the measured mixed workload, but not a claim that it wins every individual
operation.

The decision record did not change after this written review. A live
neighbouring-pod defence was not captured in the supplied evidence, so this is
labelled as a self-review rather than claimed as a peer discussion. The
required live defence and any resulting decision change remain outstanding.
