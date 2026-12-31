from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    from typing import get_type_hints

    assert solve({"FREE": 0}, "free") == 0 and solve({}, "missing") is None
    rates = {"DAY": 5}
    assert solve(rates, " Day ") == 5
    assert rates == {"DAY": 5}
    assert get_type_hints(solve, globalns=module) == {
        "rates": module["Rates"],
        "code": str,
        "return": int | None,
    }


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
