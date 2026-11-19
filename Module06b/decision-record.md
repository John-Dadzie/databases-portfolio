# Engine decision record — Kortmann plant

Replace every bracketed prompt with a measured result or an explicitly
identified design trade-off. Do not invent timings or server observations.

| Workload | Engine | Why | Evidence | Cost accepted | Stale-copy treatment |
|---|---|---|---|---|---|
| Sensor/job ingest every 30 s; crash must not lose rows | [engine] | [reason] | [Module 4/6b evidence] | [concurrency or durability cost] | [not applicable or recovery rule] |
| Month-end report over two years | [engine] | [reason] | [Module 6a measured plan and timing] | [refresh or storage cost] | [timestamp and stale alert] |
| Vendor metadata that gains fields | [engine] | [reason] | [Module 6b JSON plan] | [typing or migration cost] | [source copy stays authoritative] |
| Dashboard session state | [engine] | [reason] | [four `kv_compare.py` timings] | [query or simplicity cost] | [expiry and recreation rule] |
| Concurrent network clients | [engine] | [reason] | [actual PostgreSQL observations] | [network or operations cost] | [retry or failover rule] |

## One-engine constraint

If Kortmann could run only one engine, I would choose **[engine]** because
**[workload priority and measured evidence]**. The first workload to become
materially worse would be **[workload]**, because **[specific measured or
operational reason]**.

## Defence notes

- Neighbouring-pod challenge:
- My answer:
- What changed after the defence:
- Why:
