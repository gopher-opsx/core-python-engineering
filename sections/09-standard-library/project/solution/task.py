import csv
import json
import sqlite3
from contextlib import closing
from io import StringIO


def solve(text, minimum):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE visits(room TEXT,count INTEGER)")
        with db:
            for row in csv.DictReader(StringIO(text)):
                room = (row.get("room") or "").strip()
                try:
                    count = int(row.get("count") or "")
                except ValueError:
                    continue
                if room and count > 0:
                    db.execute("INSERT INTO visits VALUES (?,?)", (room, count))
        totals = dict(
            db.execute(
                "SELECT room,SUM(count) FROM visits GROUP BY room HAVING SUM(count)>=?",
                (minimum,),
            )
        )
        return json.dumps(totals, sort_keys=True)


if __name__ == "__main__":
    print(solve("room,count\nA,2\nB,1\nA,3\n", 2))
