import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE seats(id INTEGER PRIMARY KEY)")
    with db:
        db.execute("INSERT INTO seats VALUES (?)", (1,))
    try:
        with db:
            db.executemany("INSERT INTO seats VALUES (?)", [(2,), (1,)])
    except sqlite3.IntegrityError:
        remaining = db.execute("SELECT id FROM seats ORDER BY id").fetchall()
        print(remaining)
