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

    assert solve("12", 3) == "Fare 36"
    assert solve("0", 9) == "Fare 0"
    from importlib import import_module

    pricing = import_module("pricing")

    assert pricing.charge(4, 5) == 20


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
