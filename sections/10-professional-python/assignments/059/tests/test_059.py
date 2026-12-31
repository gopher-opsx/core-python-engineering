from pathlib import Path
from runpy import run_path


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    assert solve({}, {"tea": 0}) == ["tea"]
    assert solve({"z": 1, "a": 2, "b": 1}, {"a": 1, "b": 1, "c": 3}) == ["a", "c", "z"]


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
