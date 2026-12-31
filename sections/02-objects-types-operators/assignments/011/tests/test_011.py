from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    plan = [["run"], ["swim"]]
    backup = solve(plan)
    assert plan == [["run", "stretch"], ["swim"]]
    plan[1].append("rest")
    assert backup == [["run"], ["swim"]]
    assert backup[0] is not plan[0]
    assert solve([["ride"]]) == [["ride"]]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
