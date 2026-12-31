from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    rows = [("jo", 4), ("li", 7), ("jo", 8)]
    assert solve(rows, 7) == ["LI", "JO"]
    assert rows == [("jo", 4), ("li", 7), ("jo", 8)]
    assert solve([], 1) == []
    assert solve([("a", 5), ("a", 6)], 5) == ["A", "A"]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
