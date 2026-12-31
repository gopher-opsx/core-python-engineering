from pathlib import Path
from runpy import run_path


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    assert solve("", ["z", "a", "a"]) == ["a", "z"]
    assert solve('[project.scripts]\na="m:f"\nb="m:"\nc="x:y:z"', ["a", "b", "c"]) == [
        "b",
        "c",
    ]


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
