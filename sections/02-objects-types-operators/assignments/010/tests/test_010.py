from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(18, False, True) is False
    assert solve(8, True, False) is True
    assert solve(7, True, True) is False
    assert solve(17, False, True) is True
    assert solve(12, False, False) is False


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
