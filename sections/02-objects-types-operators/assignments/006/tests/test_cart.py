from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    task = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))
    for name in ("display", "receipt", "same_screen", "unchanged"):
        assert name in task, f"Define {name} in task.py"
    cart = task["cart"]
    assert cart == ["tea", "rice", "soap"], "Keep the customer addition"
    assert task["display"] is cart, "The display must be live"
    assert task["receipt"] == ["tea", "rice"], "Preserve the earlier cart"
    assert task["same_screen"] is True and task["unchanged"] is True
    cart.append("milk")
    assert task["display"][-1] == "milk" and "milk" not in task["receipt"]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
