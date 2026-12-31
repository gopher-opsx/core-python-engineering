import sqlite3


def solve(db: sqlite3.Connection, names):
    with db:
        db.executemany("INSERT INTO guests VALUES (?)", [(name,) for name in names])
    return [row[0] for row in db.execute("SELECT name FROM guests ORDER BY name")]
