from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve([-5, -2]) == -2 and solve([0]) == 0
    assert solve([]) is None


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
