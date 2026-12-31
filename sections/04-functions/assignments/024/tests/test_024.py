from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(507) == 12
    assert solve(0) == 0
    assert solve(9) == 9
    assert solve(999999) == 54
    assert solve(1000) == 1


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
