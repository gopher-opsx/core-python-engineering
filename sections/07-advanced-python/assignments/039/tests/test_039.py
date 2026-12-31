from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    rows = iter([("A", 2), ("B", 3), ("C", 1)])
    alerts = solve(rows, 3)
    assert next(alerts) == "A"
    assert next(rows) == ("B", 3)
    assert list(alerts) == ["C"]
    assert list(solve([], 1)) == []


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
