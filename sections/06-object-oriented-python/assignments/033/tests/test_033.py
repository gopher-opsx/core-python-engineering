from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve(3, 5) == 5
    booking = module["Booking"]
    item = booking(3)
    for invalid in (0, -2):
        try:
            item.seats = invalid
        except ValueError:
            assert item.seats == 3
        else:
            raise AssertionError("Reject invalid updates")
        try:
            booking(invalid)
        except ValueError:
            continue
        raise AssertionError("Validate construction")


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
