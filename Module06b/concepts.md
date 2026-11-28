# Module 6b — Concepts to defend

## ACID

- **Atomicity:** a transaction completes fully or leaves no partial update.
- **Consistency:** committed data continues to satisfy the declared constraints.
- **Isolation:** concurrent work does not expose an invalid intermediate state.
- **Durability:** an accepted commit survives the failures covered by the storage system.

SQLite fits the local transactional workload because one database file provides
transactional guarantees without a network hop.

## BASE

BASE is a design approach for distributed systems that permits temporary
disagreement: Basically Available, Soft state and Eventual consistency. The
Parquet report from Module 6a is a derived copy that can be stale until a
validated refresh runs; SQLite remains authoritative.

## CAP

During a network partition, a distributed system cannot guarantee both
linearizable Consistency and Availability for every request. CAP describes
that distributed trade-off; it does not require a standalone SQLite file to
choose between C and A.

## What the benches demonstrate

- SQLite JSON is flexible but still has an enforced shape and contract.
- An expression index applies only to the exact expression used by the query.
- Shelve is a simple key-value store, whereas SQLite adds SQL filtering and
  aggregation.
- PostgreSQL adds shared access, roles and server-side concurrency, while also
  adding network and infrastructure dependencies.

## References

- [SQLite JSON functions](https://www.sqlite.org/json1.html) — JSON extraction,
  table-valued functions, and JSON validity.
- [SQLite indexes on expressions](https://www.sqlite.org/expridx.html) — the
  expression-matching behavior tested in the JSON benchmark.
- [Python `shelve`](https://docs.python.org/3/library/shelve.html) — the
  key-value interface used in the comparison.
- [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
  — server-side transaction behavior and concurrent sessions.
- Martin Kleppmann, [*Designing Data-Intensive Applications*](https://dataintensive.net/)
  — distributed-system trade-offs, consistency, and the CAP discussion.
