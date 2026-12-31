from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    a = solve("A", "B")
    assert str(a) == "A->B" and a.origin == "A" and a.destination == "B"
    assert {a: 2}[solve("A", "B")] == 2
    assert a != solve("B", "A")


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
