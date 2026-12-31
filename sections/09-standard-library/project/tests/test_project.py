from pathlib import Path
from runpy import run_path


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    import json

    assert json.loads(solve("room,count\n A,2\nA,3\nB,1\nA,-3\n,4\nC,x", 5)) == {"A": 5}
    assert json.loads(solve("room,count", 1)) == {}


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
