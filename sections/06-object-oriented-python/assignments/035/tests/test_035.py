from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve("ready") == "local ready"

    class Other:
        calls = 0

        def send(self, text: str) -> str:
            self.calls += 1
            return text.upper()

    other = Other()
    assert module["Notice"](other).deliver("go") == "GO" and other.calls == 1


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
