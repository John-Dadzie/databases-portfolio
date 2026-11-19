# HSBI PostgreSQL server — Module 6b

The shared pgweb exercise is hosted by HSBI: <https://hsbi-dbs.ulno.net/>.

## Connect

1. Open the link and complete the separate pgweb Basic Authentication prompt.
2. Enter the host, port and SSL mode from the instructor's sheet.
3. Enter the database name, user and password for your assigned pod.
4. If the credential columns are unclear, ask the instructor rather than guessing.
5. Open [server-bench.sql](server-bench.sql) and run it in pgweb.

## Security

Do not place database passwords, Basic Auth credentials, or credential-bearing
screenshots in this repository or in Git history.

The Node-RED LAN endpoint is a separate service and is not automatically the
PostgreSQL or pgweb host. Use it only when the instructor explicitly requests
that connection.

## What to record

Use two query tabs to test a conflicting update: leave Tab A's transaction
open, update the same row in Tab B, commit Tab A, then inspect the final row.
Record only what actually happened. Never put passwords, tokens or credential
screenshots in this repository.
