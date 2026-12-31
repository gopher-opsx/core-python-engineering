from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve("cold", 60) == ("chiller", "late")
    assert solve("box", 30) == ("shelf", "watch")
    assert solve("cold", 29) == ("chiller", "ok")
    assert solve("new", 59) == ("shelf", "watch")
    assert solve("box", 61) == ("shelf", "late")


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
