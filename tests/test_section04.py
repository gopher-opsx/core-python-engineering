import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        ("sections/04-functions/focus/elapsed.py", ["Minutes: 50"]),
        ("sections/04-functions/focus/options.py", ["Default: 8", "Named: 24"]),
        (
            "sections/04-functions/focus/threshold.py",
            ["Indoor: True", "Outdoor: False"],
        ),
        (
            "sections/04-functions/focus/ranking.py",
            [
                "By price: [('Rail', 5), ('Bike', 5), ('Bus', 9)]",
                "Original: [('Bus', 9), ('Rail', 5), ('Bike', 5)]",
            ],
        ),
        (
            "sections/04-functions/focus/stairs.py",
            ["Routes: 5", "Repeat: 5", "Hits: 3"],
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
