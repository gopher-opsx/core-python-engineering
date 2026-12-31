from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve("3.14.7", "3.14.7", "3.14.6") == (True, False)
    assert solve("3.14.7", "3.14.6", "3.14.6") == (False, True)
    assert solve("3.14.5", "3.14.5", "3.14.5") == (True, True)
    assert solve("3.14.7", "3.14.6", "3.14.7") == (False, False)


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
