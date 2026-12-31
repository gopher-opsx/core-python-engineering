from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve([199, 101, 50]) == 2
    assert solve([]) == 0 and solve([50, 50]) == 0
    assert module["earn"](299) == 2
    a, b = module["Wallet"](), module["Wallet"]()
    a.add(500)
    assert a.points == 5 and b.points == 0


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
