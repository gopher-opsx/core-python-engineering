from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    import subprocess
    import sys

    for args, expected in [
        ([str(base / "task.py")], "Welcome"),
        (
            [
                "-c",
                "import runpy,sys;runpy.run_path(sys.argv[1])",
                str(base / "task.py"),
            ],
            "",
        ),
    ]:
        r = subprocess.run(
            [sys.executable, *args],
            timeout=5,
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
        )
        assert r.returncode == 0 and r.stdout.strip() == expected and not r.stderr
    assert solve() == 0


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
