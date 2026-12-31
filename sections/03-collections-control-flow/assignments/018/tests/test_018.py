from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve([5, 0, 10, -2, 99]) == (15, 2)
    assert solve([]) == (0, 0)
    assert solve([0, -1, 10]) == (0, 0)
    assert solve([4, 4]) == (8, 2)


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
