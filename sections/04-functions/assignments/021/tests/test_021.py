from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert solve(3) == 12
    assert solve(3, seats=2) == 6
    assert solve(5, seats=1) == 5
    for args, kwargs in [((3, 2), {}), ((), {"tables": 3})]:
        try:
            solve(*args, **kwargs)
        except TypeError:
            continue
        raise AssertionError("Call should have been rejected")


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
