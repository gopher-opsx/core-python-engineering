from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve("studio", "13", 10, 25) == "STUDIO 75 cents over=True"
    assert solve("a", "10", 10, 25) == "A 0 cents over=False"
    assert solve("b", "09", 10, 25) == "B 0 cents over=False"
    assert solve("lab", "2", 0, 0) == "LAB 0 cents over=True"


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
