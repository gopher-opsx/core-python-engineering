from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    events = [("register", "C"), ("register", "B"), ("borrow", "C")]
    assert solve(events) == ["B"]
    assert solve(events + [("return", "C")]) == ["B", "C"]
    assert solve([]) == []
    for bad in [
        ("borrow", "C"),
        ("return", "B"),
        ("register", "B"),
        ("borrow", "Z"),
        ("sell", "B"),
    ]:
        try:
            solve(events + [bad])
        except ValueError:
            continue
        raise AssertionError("Invalid event accepted")


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
