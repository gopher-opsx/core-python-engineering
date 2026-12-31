from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]

    def fee(n, tax=0):
        return 10 // n + tax

    log = []
    wrapped = solve(fee, log)
    assert wrapped.__name__ == "fee" and wrapped.__wrapped__ is fee
    assert wrapped(2, tax=1) == 6
    try:
        wrapped(0)
    except ZeroDivisionError:
        pass
    assert log == ["fee", "fee"]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
