from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(12, 5) == 7
    assert solve(4, 6) == 0
    assert solve(5, 5) == 0
    assert solve(8, 0) + solve(2, 1) == 9


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
