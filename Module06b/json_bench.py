"""Exercise SQLite JSON functions and expression-index behavior."""

import sqlite3
from pathlib import Path


HERE = Path(__file__).resolve().parent
DB = HERE / "polyglot.db"


def main():
    DB.unlink(missing_ok=True)
    connection = sqlite3.connect(DB)

    connection.executescript("""
        CREATE TABLE device (
            device_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            meta TEXT NOT NULL CHECK (json_valid(meta))
        ) STRICT;

        INSERT INTO device(name, meta) VALUES
            ('cnc-01', '{"vendor":"Siemens","firmware":"4.2","calibrated":"2026-01-10"}'),
            ('cnc-02', '{"vendor":"Fanuc","firmware":"3.9"}'),
            ('molder-07', '{"vendor":"Arburg","firmware":"8.1","calibrated":"2025-11-02","nozzle_mm":2.5}');
    """)

    print("SQLite version:", sqlite3.sqlite_version)
    print("json_extract:",
          connection.execute(
              "SELECT name, json_extract(meta, '$.vendor') "
              "FROM device ORDER BY device_id"
          ).fetchall())
    print("operator ->>:",
          connection.execute(
              "SELECT name, meta ->> '$.firmware' "
              "FROM device ORDER BY device_id"
          ).fetchall())
    print("json_each:",
          connection.execute(
              "SELECT d.name, j.key, j.value "
              "FROM device d, json_each(d.meta) j "
              "WHERE d.name = ? ORDER BY j.key",
              ("cnc-01",)
          ).fetchall())

    try:
        connection.execute(
            "INSERT INTO device(name, meta) VALUES (?, ?)",
            ("broken", "not-json"),
        )
    except sqlite3.IntegrityError as exc:
        print("invalid JSON rejected:", exc)

    connection.execute(
        "CREATE INDEX ix_device_vendor "
        "ON device(json_extract(meta, '$.vendor'))"
    )

    tests = (
        (
            "json_extract expression",
            "SELECT name FROM device "
            "WHERE json_extract(meta, '$.vendor') = 'Fanuc'",
        ),
        (
            "same ->> expression before matching index",
            "SELECT name FROM device "
            "WHERE meta ->> '$.vendor' = 'Fanuc'",
        ),
    )

    for label, sql in tests:
        print(label, "result:", connection.execute(sql).fetchall())
        print(label, "plan:",
              connection.execute("EXPLAIN QUERY PLAN " + sql).fetchall())

    connection.execute(
        "CREATE INDEX ix_device_vendor_arrow "
        "ON device(meta ->> '$.vendor')"
    )
    print("same arrow query after matching index:", connection.execute(
        "EXPLAIN QUERY PLAN "
        "SELECT name FROM device WHERE meta ->> '$.vendor' = 'Fanuc'"
    ).fetchall())

    connection.close()


if __name__ == "__main__":
    main()
