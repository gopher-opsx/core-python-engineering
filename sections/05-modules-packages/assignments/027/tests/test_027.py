from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    import sys

    sys.path.insert(0, str(base))
    try:
        module = run_path(str(base / "task.py"))
        verify(module["solve"])
    finally:
        sys.path.pop(0)


def verify(solve):

    assert solve(7) == "summer" and solve(9) == "other"
    assert solve(6) == "summer" and solve(8) == "summer"
    from importlib import import_module

    festival = import_module("festival")

    assert festival.season(1) == "other"


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
