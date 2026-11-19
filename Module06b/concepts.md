# Module 6b — Concepts

## ACID

- **Atomicity:** a transaction completes entirely or leaves no partial update.
- **Consistency:** committed changes respect declared database constraints.
- **Isolation:** concurrent transactions do not expose invalid intermediate states.
- **Durability:** accepted commits survive the failures the storage system covers.

SQLite is suitable for the course's local transactional workload because a
single database file provides ACID transactions and point-in-time control.

## BASE

BASE describes distributed systems that allow temporary disagreement:
Basically Available, Soft state, and Eventual consistency. A Parquet copy in
Module 6a is an example of derived, potentially stale data that is reconciled
by a scheduled refresh.

## CAP

Under a network partition, a distributed system trades consistency and
availability. This is a partition-scenario statement, not an assertion that
every standalone SQLite file must choose either C or A.

## What the benches demonstrate

- SQLite JSON is flexible but still has an enforced shape and contract.
- An expression index applies only to the exact expression used by the query.
- Shelve is a simple key-value store, whereas SQLite adds SQL filtering and
  aggregation.
- PostgreSQL adds shared access and server-side concurrency, along with network
  and infrastructure dependencies.
