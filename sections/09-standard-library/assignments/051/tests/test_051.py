from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    with TemporaryDirectory() as folder:
        root = Path(folder)
        assert solve(root / "missing") == []
        (root / "z.txt").mkdir()
        for name in ("b.txt", "a.txt", "other.csv", "z.txt/n.txt"):
            (root / name).write_text("tea")
        (root / "c.txt").touch()
        assert solve(root) == ["a.txt", "b.txt"]


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
