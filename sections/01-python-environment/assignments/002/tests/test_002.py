from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(7, 9, 2) == 45
    assert solve(7, 9, 7) == 0
    assert solve(0, 8) == 0
    assert solve(3, 12) == 36
    assert solve(7, 9) == 63


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
