from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(("Jo", "Sam", "Li")) == ("Jo to Li", ["Sam"])
    assert solve(("A", "B")) == ("A to B", [])
    assert solve(("A", "B", "B", "D")) == ("A to D", ["B", "B"])


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
