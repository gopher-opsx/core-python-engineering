import subprocess
import sys
from pathlib import Path
from runpy import run_path

import pytest

ROOT = Path(__file__).resolve().parents[1] / "sections"
SHIPPING = ROOT / "04-functions/focus/shipping.py"


@pytest.mark.parametrize(
    "script, expected",
    [
        (
            "02-objects-types-operators/focus/playlist.py",
            """Equal titles: True
Same list: False
Player: ['Rain', 'Wind']
Remote: ['Sun']
Saved: ['Rain']""",
        ),
        (
            "03-collections-control-flow/focus/returns.py",
            """Checked: Dune
Next two: ['Emma', 'Dune']
Pending: ['Emma', 'Dune', 'Jazz', 'Emma', 'Home']
Shelf view: ['Dune', 'Emma', 'Emma', 'Home', 'Jazz']
Original: ['Dune', 'Emma', 'Dune']""",
        ),
        (
            "04-functions/focus/shipping.py",
            """4999 cents -> 5399 cents
5000 cents -> 5000 cents
Rejected: Subtotal must be positive""",
        ),
    ],
)
def test_focus(script: str, expected: str) -> None:
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / script)],
        cwd=ROOT.parent,
        capture_output=True,
        encoding="utf-8",
        check=True,
        timeout=20,
        stdin=subprocess.DEVNULL,
    )
    assert result.stdout.splitlines() == expected.splitlines()
    assert result.stderr == ""


def test_shipping_policy() -> None:
    quote = run_path(str(SHIPPING))["quote"]
    assert quote(100, free_at=101, fee=3) == 103
    assert quote(102, free_at=101, fee=3) == 102
    for subtotal, threshold, fee in [(0, 1, 0), (1, 0, 0), (1, 1, -1)]:
        with pytest.raises(ValueError):
            quote(subtotal, free_at=threshold, fee=fee)
