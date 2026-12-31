from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(["pen", "pad"], ["pen", "pen", "bag"]) == (["pad"], ["bag"])
    assert solve(["z", "a"], []) == (["a", "z"], [])
    assert solve(["a"], ["a", "a"]) == ([], [])
    assert solve([], ["z", "a"]) == ([], ["a", "z"])


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
