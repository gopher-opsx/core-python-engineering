from pathlib import Path
from runpy import run_path

import pytest


def check(folder: str) -> None:
    task = run_path(str(Path(__file__).resolve().parents[1] / folder / "task.py"))
    line_total, invoice = task["line_total"], task["invoice"]
    assert line_total(125, 3) == 375
    assert line_total(0, 1) == 0
    lines = [(125, 3), (50, 2)]
    assert invoice(lines, voucher=75) == 400
    assert lines == [(125, 3), (50, 2)]
    assert invoice([], voucher=0) == 0
    assert invoice([(1, 1)], voucher=5) == 0
    with pytest.raises(TypeError):
        invoice(lines, 1)
    for price, units in [(-1, 1), (1, 0), (1, -1)]:
        with pytest.raises(ValueError):
            line_total(price, units)
        with pytest.raises(ValueError):
            invoice([(1, 1), (price, units)], voucher=100)
    with pytest.raises(ValueError):
        invoice([], voucher=-1)


def test_reference() -> None:
    check("solution")


if __name__ == "__main__":
    check("starter")
    print("All checks passed")
