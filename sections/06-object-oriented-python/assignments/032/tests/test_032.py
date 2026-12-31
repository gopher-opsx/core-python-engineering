from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve(" 7 ") == "7 pcs"
    stock = module["Stock"]
    assert stock.clean(" x ") == "x" and stock.unit == "pcs"
    assert isinstance(stock.__dict__["clean"], staticmethod)
    assert isinstance(stock.__dict__["parse"], classmethod)
    assert stock.parse("13").count == 13


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
