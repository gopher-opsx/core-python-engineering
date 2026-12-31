from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    names = ["clean", "pay", "log"]
    ranked = solve(names, len)
    assert ranked == ["pay", "log", "clean"]
    assert names == ["clean", "pay", "log"] and ranked is not names
    assert solve(names, lambda text: -len(text)) == names
    assert solve(["z", "a"], len) == ["z", "a"]
    assert solve([], len) == []


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
