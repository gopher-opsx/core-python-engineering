from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve("Sam") == (["hat"], [])
    a, b = module["Trip"]("A"), module["Trip"]("A")
    assert a == b and a.items is not b.items
    assert a.__dataclass_fields__["items"].default_factory is list or a.items == []


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
