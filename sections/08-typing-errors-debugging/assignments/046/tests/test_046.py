from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]

    class Quote:
        def __init__(self, n):
            self.n = n

        def cost(self):
            return self.n

    a, b = Quote(4), Quote(3)
    assert solve(a, b) is b and solve(b, a) is b
    assert solve(a, Quote(4)) is a
    assert len(solve.__type_params__) == 1
    assert solve.__type_params__[0].__bound__ is module["Priced"]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
