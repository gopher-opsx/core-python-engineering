from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve([" tea ", " "], ["strip", "nonempty", "upper"]) == ["TEA"]
    assert solve([" "], ["nonempty", "strip"]) == [""]
    assert solve(["x"], []) == ["x"]
    assert next(module["upper"](iter(["b"]))) == "B"
    for action in [lambda: solve([], ["bad"]), lambda: module["stage"]("strip")(str)]:
        try:
            action()
        except ValueError:
            continue
        raise AssertionError


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
