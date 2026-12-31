from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve("work", "system", "training") == (True, False)
    assert solve("base", "base", "base") == (False, True)
    assert solve("work", "system", "work") == (True, True)
    assert solve("base", "base", "work") == (False, False)
    assert solve("abc", "xyz", "xyz") == (True, False)


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
