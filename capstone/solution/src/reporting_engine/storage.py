import sqlite3
from contextlib import closing
from pathlib import Path


def save(path: Path, totals: dict[str, int]) -> dict[str, int]:
    with closing(sqlite3.connect(path, timeout=3)) as db, db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS totals(item TEXT PRIMARY KEY,units INTEGER)"
        )
        db.execute("DELETE FROM totals")
        db.executemany("INSERT INTO totals VALUES (?,?)", totals.items())
        return dict(db.execute("SELECT item,units FROM totals ORDER BY item"))
