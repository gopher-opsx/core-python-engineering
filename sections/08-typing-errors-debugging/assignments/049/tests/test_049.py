from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve(10, [3, -2]) == 13
    assert solve(5, [-2, 4]) == 9
    assert solve(0, [-1, 0]) == 0 and solve(4, []) == 4


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
