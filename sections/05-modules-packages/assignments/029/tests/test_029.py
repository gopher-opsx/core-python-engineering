from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve(["ruff", "pytest"], ["ruff"]) == ["pytest"]
    assert solve(["b", "a", "a"], ["c"]) == ["a", "b"]
    assert solve([], ["a"]) == []


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
