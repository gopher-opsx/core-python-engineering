from pathlib import Path
from runpy import run_path
import pytest


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    assert solve("{}", {}) == "csv"
    assert solve('{"format":"json"}', {}) == "json"
    assert solve('{"format":"csv"}', {"FORMAT": " JSON "}) == "json"
    for v in ("", "other", 1):
        with pytest.raises(ValueError):
            solve("{}", {"FORMAT": v})


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
