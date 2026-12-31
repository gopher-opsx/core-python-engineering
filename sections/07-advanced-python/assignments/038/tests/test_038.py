from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    it = solve(4, 5)
    assert iter(it) is it and next(it) == 4
    assert list(it) == [5] and list(it) == []
    assert list(solve(5, 3)) == []


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
