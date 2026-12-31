from pathlib import Path
from runpy import run_path


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    assert solve([]) == []
    assert solve(["ZZ02", "AA01", "AA01x", "bad"] * 2 + ["AB00"]) == ["AA01", "ZZ02"]


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
