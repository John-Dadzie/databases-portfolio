# Reflection 6b — Polyglot persistence

## Take-away

An engine should be selected for a measured workload rather than by label.
SQLite can enforce JSON validity and support session queries, while DuckDB
over Parquet is a better analytical copy for large historical reports.

## What was good?

The JSON bench made the expression-index rule visible: `json_extract` used its
matching index, while the equivalent-looking `->>` predicate initially
scanned. The key-value run also demonstrated a capability Shelve does not
provide: SQL filtering and aggregation across sessions.

## What was difficult?

The timings changed noticeably between runs, especially for Shelve and the
repeated SQLite point reads. That made it important to report the exact run
and avoid turning one machine's numbers into a universal claim.

In my latest 50,000-entry run, Shelve took 161.027 s to set and 0.559 s to get;
SQLite took 0.158 s to set and 4.163 s to get. SQLite also returned a
cross-session count of 12,500.

## Self-review (no live peer discussion)

Shelve was faster for repeated point reads, while SQLite was faster for bulk
writes and supported cross-session SQL filtering. I would choose SQLite for
that mixed workload, not because it wins every operation. No live peer
discussion was held, so this is my own review rather than peer feedback.

## How did you verify AI suggestions?

I reran both Module 6b scripts, checked the SQLite version and JSON results,
read the `EXPLAIN QUERY PLAN` outputs, confirmed invalid JSON was rejected,
and recorded the four key-value timings. I added the November 19 pgweb
screenshots to [Module06b/evidence](../Module06b/evidence/); they show a
successful query and sequential update, but do not prove concurrent writes.
The two-writer test could not be completed because the portal was closed, and
the November 28 review marks it not run. I have not inferred its outcome. I
compared the local engine choices with the measured Module 6a plans and
timings instead of accepting a generic "use the fastest database"
recommendation.

## Help and extra work

No external help or additional peer feedback was recorded for this module.
The extra verification consisted of rerunning both local benchmarks and
reviewing the previously recorded pgweb query notes. The server transaction
test and live peer defence remain to be completed.
