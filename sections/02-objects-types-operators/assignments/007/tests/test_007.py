from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(23, 5) == (4, 3)
    assert solve(10, 5) == (2, 0)
    assert solve(0, 4) == (0, 0)
    assert solve(1, 8) == (0, 1)


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
