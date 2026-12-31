from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    cfg = {"mode": "live"}
    with solve(cfg, "test"):
        assert cfg["mode"] == "test"
        try:
            with solve(cfg, "deep"):
                assert cfg["mode"] == "deep"
                raise RuntimeError
        except RuntimeError:
            pass
        else:
            raise AssertionError
        assert cfg["mode"] == "test"
    assert cfg["mode"] == "live"


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
