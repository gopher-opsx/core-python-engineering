from pathlib import Path
from runpy import run_path
import pytest


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]

    def fee(n):
        if n < 0:
            raise ValueError
        return 4 if n < 20 else 0

    solve(fee)
    for bad in (
        lambda n: fee(n) if n != 20 else 4,
        lambda n: 0,
        lambda n: 4 if n < 20 else 0,
    ):
        with pytest.raises((AssertionError, pytest.fail.Exception)):
            solve(bad)


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
