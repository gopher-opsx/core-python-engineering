from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    solve = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))[
        "solve"
    ]
    assert (
        solve("lab/python", "3.14.7", "lab", "system", "3.14.7")
        == "lab/python 3.14.7 isolated=True match=True"
    )
    assert (
        solve("py", "3.14.6", "base", "base", "3.14.7")
        == "py 3.14.6 isolated=False match=False"
    )
    assert (
        solve("py", "3.14.7", "base", "base", "3.14.7")
        == "py 3.14.7 isolated=False match=True"
    )


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
