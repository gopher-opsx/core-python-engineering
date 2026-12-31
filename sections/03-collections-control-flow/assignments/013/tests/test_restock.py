from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    task = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))
    restock = task["restock"]
    counts = [4, 0, 7, 4, 5]
    assert restock(counts, 5) == [1, 5, 1], "Preserve duplicates and bin order"
    assert counts == [4, 0, 7, 4, 5], "Input changed"
    assert restock([], 4) == []
    assert restock([3, 4], 3) == []
    assert restock([0, 1, 2], 2) == [2, 1]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
