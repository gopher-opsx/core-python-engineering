from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    rows = [("tea", 2), ("rice", 0), ("tea", 3)]
    catalog = {"tea", "rice", "oil"}
    assert solve(rows, catalog, 5) == ({"tea": 5, "rice": 0}, ["rice"], ["oil"])
    assert rows == [("tea", 2), ("rice", 0), ("tea", 3)] and catalog == {
        "tea",
        "rice",
        "oil",
    }
    assert solve([], {"z", "a"}, 1) == ({}, [], ["a", "z"])
    assert solve([("z", 0), ("a", 1)], set(), 2) == ({"z": 0, "a": 1}, ["a", "z"], [])


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
