from pathlib import Path
from runpy import run_path


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    from typing import get_type_hints

    assert solve([None, " A ", "", " ", "A"]) == ["A", "A"]
    assert solve([]) == [] and solve.__doc__
    assert get_type_hints(solve) == {"names": list[str | None], "return": list[str]}


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
