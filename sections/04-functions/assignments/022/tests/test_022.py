from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    small, big = solve(50), solve(80)
    assert callable(small) and callable(big)
    assert small(60) is True and big(60) is False
    assert small(50) is True and small(49) is False
    assert big(80) is True and small(60) is True


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
