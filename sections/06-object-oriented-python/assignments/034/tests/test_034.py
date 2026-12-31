from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve() == "box insured express"
    assert module["Express"]().render() == "box express"
    assert module["Insured"]().render() == "box insured"
    assert module["Shipment"].__bases__ == (module["Express"], module["Insured"])


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
