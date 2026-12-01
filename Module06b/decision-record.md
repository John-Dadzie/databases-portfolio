# Engine decision record — Kortmann plant

This decision uses measured evidence from Modules 4, 6a and 6b. The screenshots
in [evidence/](evidence/) confirm successful browser-based PostgreSQL queries,
a two-row result, and a sequential update to `parts_produced = 3`. They do not
demonstrate concurrent writers or a server-stop failure. The defence notes
below are an evidence-based self-review, not a claimed peer conversation.

| Workload | Engine | Why | Evidence | Cost accepted | Stale-copy treatment |
|---|---|---|---|---|---|
| Sensor/job ingest every 30 s; crash must not lose rows | SQLite | Local transactional writes and replay-safe UPSERT ingestion keep the operational source authoritative. | Module 4 replay test: six input rows leave three database rows after two runs. | Conflicting writes are serialized and the local file needs backup/recovery. | Replay the readings with the idempotent UPSERT; do not make a derived copy authoritative. |
| Month-end report over two years | DuckDB over Parquet | Columnar analytical execution is better suited to large historical scans than the operational store. | Module 6a: DuckDB was 115.6x faster for the dashboard aggregate and 32.0x faster for the monthly query; Parquet checksum matched SQLite. | The analytical copy needs a refresh and verification step. | Show the last successful refresh time and mark the report stale if row count or checksum validation fails. |
| Vendor metadata that gains fields | SQLite JSON | Vendor-specific fields can evolve without a table migration while remaining queryable beside relational data. | `json_valid` rejected invalid JSON; matching `json_extract` used `SEARCH ... USING INDEX`, while `->>` initially produced `SCAN`. | JSON has weaker column-level typing and indexes must match the query expression. | Keep the SQLite JSON as the source of truth and rebuild any derived copy from it. |
| Dashboard session state | SQLite | SQLite was much faster for bulk writes in the measured run and supports cross-session SQL filtering. | Fresh 50,000-entry run: Shelve 161.027 s set/0.559 s get; SQLite 0.158 s set/4.163 s get; cross-session count 12,500. | The point-read loop was slower than Shelve in this run and the schema is more involved. | Expire sessions according to policy and recreate them; session state is not the durable business source. |
| Concurrent network clients | PostgreSQL | A shared server is the appropriate boundary when multiple network clients must coordinate writes. | Screenshots show successful pgweb queries and a sequential update; concurrent-writer behavior remains untested. | Network availability, credentials, server administration and retry handling. | Reconnect/retry deliberately and surface server unavailability to the application. |

## One-engine constraint

If Kortmann could run only one engine, I would choose **SQLite** because it
supports the current ingest, relational records, JSON metadata and session
state without adding a network dependency. The first workload to become
materially worse would be the two-year month-end report, because the measured
analytical advantage of DuckDB over the Parquet copy would be lost.

## Written self-review (not a live peer defence)

- Question: Shelve was faster for repeated point reads, so why choose SQLite?
- Assessment: The dashboard also needs cross-session filtering, and SQLite was much faster for bulk writes in this measured run. The decision follows the mixed workload rather than one loop.
- Decision change: No row changed during this self-review.
- Limitation: A live peer discussion was not held, so this is not peer-defence evidence.

## Submission gate

- [x] JSON output and both expression-index plans recorded.
- [x] Four key-value timings and the SQLite-only query recorded.
- [x] Module 4 ingest and Module 6a analytical evidence linked to the decisions.
- [x] Successful PostgreSQL connection, query, and sequential update supported by screenshots in [evidence/](evidence/).
- [ ] Run and record the two-tab second-writer transaction test.
- [ ] Record the three server observations, including an observed server-stop failure.
- [ ] Complete and record a live peer defence, including whether the decision changed.
- [x] Written evidence-based self-review recorded; it is not a substitute for the live peer defence.
