from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    base = {"meal": "veg"}
    choices = {"meal": "none"}
    result = solve(base, choices)
    assert result == ({"meal": "none"}, "any")
    assert base == {"meal": "veg"} and choices == {"meal": "none"}
    assert result[0] is not choices
    assert solve({"seat": "aisle"}, {"seat": ""}) == ({"seat": ""}, "")
    assert solve({"seat": "window"}, {})[1] == "window"


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
