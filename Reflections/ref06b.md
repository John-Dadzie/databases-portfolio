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

## Peer/pod discussion

The evidence-based self-review challenged the SQLite session decision because
Shelve was faster for repeated point reads. I kept SQLite because the measured
workload also included much faster bulk writes and a cross-session SQL count of
12,500. No decision-record row changed. A live peer discussion was not
provided, so this paragraph does not claim one occurred.

## How did you verify AI suggestions?

I ran both Module 6b scripts, checked the SQLite version and JSON results,
read both `EXPLAIN QUERY PLAN` outputs, confirmed invalid JSON was rejected,
and recorded the four measured key-value timings. I also verified the supplied
pgweb screenshots against the visible SQL results: the connection was to
`pod17`, the machine query returned two rows, and machine 1 showed
`parts_produced = 3`. I compared the choices with the measured Module 6a
plans and timings instead of accepting a generic "use the fastest database"
recommendation.

## Help and extra work

No external help or additional peer feedback was recorded for this module.
The extra verification consisted of rerunning both local benchmarks and
checking the supplied pgweb screenshots against the documented SQL results.
