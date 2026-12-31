from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    import sys

    sys.path.insert(0, str(base))
    try:
        module = run_path(str(base / "task.py"))
        verify(module["solve"], base)
    finally:
        sys.path.pop(0)


def verify(solve, base: Path):

    import sys
    import subprocess

    imported = subprocess.run(
        [sys.executable, "-B", "-c", "import task"],
        cwd=base,
        capture_output=True,
        timeout=5,
    )
    assert imported.returncode == 0 and not imported.stdout and not imported.stderr
    assert solve("4", 7) == "Print 28 cents"
    assert solve("0") == "Print 0 cents"
    for raw, status, message in [
        ("8", 0, "Print 40 cents"),
        ("-1", 2, "Invalid pages"),
        ("bad", 2, "Invalid pages"),
    ]:
        r = subprocess.run(
            [sys.executable, str(base / "task.py"), raw],
            capture_output=True,
            text=True,
            stdin=subprocess.DEVNULL,
            timeout=5,
        )
        assert (r.returncode, r.stdout.strip()) == (status, message)


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
