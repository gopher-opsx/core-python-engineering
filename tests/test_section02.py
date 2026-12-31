import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        (
            "sections/02-objects-types-operators/focus/money.py",
            [
                "Float: 0.30000000000000004",
                "Exact: 0.3",
                "Equal to float target: False",
            ],
        ),
        (
            "sections/02-objects-types-operators/focus/labels.py",
            ["Sample: apsre-1", "Ticket: SERVER-01"],
        ),
        (
            "sections/02-objects-types-operators/focus/presence.py",
            ["Is configured: True", "Truthy: False", "With fallback: 10"],
        ),
        (
            "sections/02-objects-types-operators/focus/admission.py",
            ["Ungrouped: True", "Policy: False"],
        ),
        (
            "sections/02-objects-types-operators/focus/drafts.py",
            ["Original: [['tea', 'milk']]", "Snapshot: [['tea']]"],
        ),
        (
            "sections/02-objects-types-operators/focus/wire.py",
            ["Characters: 4", "Bytes: 5", "Round trip: True"],
        ),
    ],
)
def test_prepared_output(file: str, expected: list[str]) -> None:
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", file],
        cwd=Path(__file__).resolve().parents[1],
        stdin=subprocess.DEVNULL,
        timeout=20,
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    assert not result.stderr
    assert result.stdout.splitlines() == expected
