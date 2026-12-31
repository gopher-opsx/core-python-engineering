from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(3, 8, 2) == 62.5
    assert solve(3, 8) == 37.5
    assert solve(0, 4) == 0
    assert solve(12, 10) == 120
    assert solve(0, 2, 3) == 150


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
