from pathlib import Path
from runpy import run_path


def check(side):
    solve = run_path(str(Path(__file__).resolve().parents[1] / side / "task.py"))[
        "solve"
    ]
    import logging
    import io

    stream = io.StringIO()
    log = logging.Logger("test")
    log.addHandler(logging.StreamHandler(stream))
    assert solve(["a@b", "secret", "x"], log) == 1
    assert stream.getvalue().splitlines() == ["invalid row 1", "invalid row 2"]
    assert solve([], log) == 0


def test_reference():
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
