from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    base = solve()

    class Mail(base):
        label = "mail"

    for attrs in [{}, {"label": "  "}, {"label": 2}]:
        try:
            type("Invalid", (Mail,), attrs)
        except ValueError:
            continue
        raise AssertionError


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
