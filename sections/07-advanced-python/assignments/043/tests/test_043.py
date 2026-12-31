from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    base = Path(__file__).resolve().parents[1] / folder
    module = run_path(str(base / "task.py"))
    solve = module["solve"]
    a, b = solve(), solve()
    a.name, a.city, b.name = " Jo ", " Lima ", "Bo"
    assert (a.name, a.city, b.name) == ("Jo", "Lima", "Bo")
    a.name = " Kim "
    assert a.name == "Kim" and type(a).name is vars(type(a))["name"]


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
