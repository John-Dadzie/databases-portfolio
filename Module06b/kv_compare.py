"""Compare 50,000 key-value operations with Shelve and SQLite."""

import shelve
import sqlite3
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
N = 50_000


def timed(operation):
    start = time.perf_counter()
    operation()
    return time.perf_counter() - start


def main():
    shelf_path = str(HERE / "sessions")
    with shelve.open(shelf_path) as database:
        database.clear()
        shelf_set = timed(
            lambda: [
                database.__setitem__(
                    f"session-{i}",
                    f"user-{i % 100}:filter=city:{i % 4}",
                )
                for i in range(N)
            ]
        )
        shelf_get = timed(
            lambda: [
                database.__getitem__(f"session-{i}")
                for i in range(N)
            ]
        )

    connection = sqlite3.connect(HERE / "sessions.db")
    connection.execute(
        "CREATE TABLE IF NOT EXISTS session(k TEXT PRIMARY KEY, v TEXT)"
    )
    connection.execute("DELETE FROM session")

    values = (
        (
            f"session-{i}",
            f"user-{i % 100}:filter=city:{i % 4}",
        )
        for i in range(N)
    )
    sqlite_set = timed(
        lambda: (
            connection.executemany(
                "INSERT OR REPLACE INTO session(k, v) VALUES (?, ?)",
                values,
            ),
            connection.commit(),
        )
    )
    sqlite_get = timed(
        lambda: [
            connection.execute(
                "SELECT v FROM session WHERE k = ?",
                (f"session-{i}",),
            ).fetchone()
            for i in range(N)
        ]
    )

    print(f"shelve set={shelf_set:.3f}s get={shelf_get:.3f}s")
    print(f"sqlite set={sqlite_set:.3f}s get={sqlite_get:.3f}s")
    print(
        "SQLite cross-session query:",
        connection.execute(
            "SELECT COUNT(*) FROM session WHERE v LIKE ?",
            ("%filter=city:2%",),
        ).fetchone()[0],
    )
    print(
        "SQLite-only capability demonstrated: SQL aggregation and filtering "
        "across values without loading every key into application code."
    )
    connection.close()


if __name__ == "__main__":
    main()
