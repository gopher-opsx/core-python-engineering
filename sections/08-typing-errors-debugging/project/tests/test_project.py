from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    good = {"name": "A", "workers": 2}
    assert solve(
        [{"name": " A ", "workers": 2}, {"name": "B", "workers": 0}, good]
    ) == ([good, good], [(1, "workers")])
    assert solve([{"name": " ", "workers": "3"}, {**good, "x": 1}]) == (
        [],
        [(0, "name"), (0, "workers"), (1, "x")],
    )
    assert solve([None]) == ([], [(0, "<row>")])
    assert solve([]) == ([], [])


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
