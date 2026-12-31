from pathlib import Path
from runpy import run_path
import pytest


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    import sqlite3
    from contextlib import closing

    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE guests(name TEXT PRIMARY KEY)")
        assert solve(db, ["Z", "O'Neil"]) == ["O'Neil", "Z"]
        with pytest.raises(sqlite3.IntegrityError):
            solve(db, ["A", "Z"])
        assert solve(db, []) == ["O'Neil", "Z"]


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
