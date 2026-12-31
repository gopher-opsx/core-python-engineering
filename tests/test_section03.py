import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        (
            "sections/03-collections-control-flow/focus/journey.py",
            ["Stops: ['Leeds', 'Derby']", "York to Bath"],
        ),
        (
            "sections/03-collections-control-flow/focus/settings.py",
            ["Copies: 0", "Paper: A4", "Tray: auto"],
        ),
        (
            "sections/03-collections-control-flow/focus/attendance.py",
            ["Missing: ['Ari']", "Walk-ins: ['Sol']", "Both: ['Bo', 'Kai']"],
        ),
        (
            "sections/03-collections-control-flow/focus/routing.py",
            ["Desk: accounts", "Priority: urgent"],
        ),
        (
            "sections/03-collections-control-flow/focus/tally.py",
            ["1 12", "3 20", "Batch: 20"],
        ),
        (
            "sections/03-collections-control-flow/focus/readings.py",
            ["Eligible: [50, 50, 90]", "Levels: [5, 9]"],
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
