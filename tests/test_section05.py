import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        (
            "sections/05-modules-packages/026-modules-and-imports.py",
            ["Loading fares", "Same module: True", "Three riders: 12"],
        ),
        ("sections/05-modules-packages/027-packages.py", ["Manifest: BOX-007"]),
        (
            "sections/05-modules-packages/028-application-entry-points.py",
            ["Ready for dispatch"],
        ),
        ("sections/05-modules-packages/029-dependency-management.py", ["Match: True"]),
        (
            "sections/05-modules-packages/030-project-architecture.py",
            ["Estimate: 72 credits"],
        ),
    ],
)
def test_prepared_output(file: str, expected: list[str]) -> None:
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", file],
        cwd=Path(__file__).resolve().parents[1],
        stdin=subprocess.DEVNULL,
        timeout=20,
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    assert not result.stderr
    assert result.stdout.splitlines() == expected
