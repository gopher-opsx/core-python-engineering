from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    assert solve("80") == 80
    assert solve("1") == 1 and solve("65535") == 65535
    for text in ("0", "65536"):
        try:
            solve(text)
        except module["PortError"] as error:
            assert error.__cause__ is None
        else:
            raise AssertionError("expected range failure")
    try:
        solve("x")
    except module["PortError"] as e:
        assert isinstance(e.__cause__, ValueError)
    else:
        raise AssertionError
    try:
        solve(None)
    except TypeError:
        pass
    else:
        raise AssertionError


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
