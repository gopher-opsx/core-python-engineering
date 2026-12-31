from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    from pydantic import ValidationError

    for value in (0, 2, 5):
        assert solve({"retries": value}) == {"retries": value}
    for data in [{"retries": v} for v in [-1, 6, "2", True]] + [
        {},
        {"retries": 1, "x": 0},
    ]:
        try:
            solve(data)
        except ValidationError:
            continue
        raise AssertionError


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
