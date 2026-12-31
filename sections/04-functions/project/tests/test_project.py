from pathlib import Path
from runpy import run_path


def check(folder: str) -> None:
    module = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))
    solve = module["solve"]
    line_cost = module["line_cost"]
    assert line_cost(125, 3) == 375
    assert line_cost(0, 1) == 0
    for price, quantity in [(-1, 1), (0, 0), (1, -1)]:
        try:
            line_cost(price, quantity)
        except ValueError:
            continue
        raise AssertionError("Invalid line was accepted")
    try:
        solve([], lambda amount: 0)
    except TypeError:
        pass
    else:
        raise AssertionError("discount must be keyword-only")
    rows = [(350, 2), (100, 1)]
    calls: list[int] = []

    def tenth(amount: int) -> int:
        calls.append(amount)
        return amount // 10

    assert solve(rows, discount=tenth) == 720 and calls == [800]
    assert solve(rows, discount=lambda n: 0) == 800
    assert rows == [(350, 2), (100, 1)]
    assert solve([], discount=lambda n: 0) == 0
    assert solve(rows, discount=lambda n: n) == 0
    for lines, amount in [
        ([(-1, 1)], 0),
        ([(2, 0)], 0),
        ([(1, -1)], 0),
        ([(1, 1)], 2),
        ([(1, 1)], -1),
    ]:
        try:
            solve(lines, discount=lambda n: amount)
        except ValueError:
            continue
        raise AssertionError("Expected a validation failure")


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
