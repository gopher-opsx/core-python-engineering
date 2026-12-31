import subprocess
import sys
from pathlib import Path
import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        ("sections/10-professional-python/056-automated-testing.py", ["6"]),
        (
            "sections/10-professional-python/057-code-quality.py",
            ["Guest", "Guest", "Ada"],
        ),
        (
            "sections/10-professional-python/058-logging-and-reliability.py",
            [
                "INFO row=0 accepted",
                "WARNING row=1 invalid units",
                "WARNING row=2 nonpositive units",
                "1",
            ],
        ),
        (
            "sections/10-professional-python/059-capstone-implementation.py",
            ["csv {'tea': 5}", "json {'tea': 5}", "http {'tea': 5}"],
        ),
        (
            "sections/10-professional-python/060-packaging-and-ci.py",
            ["reporting_engine.cli:main True"],
        ),
    ],
)
def test_example(file, expected):
    result = subprocess.run(
        [sys.executable, "-I", "-B", file],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
        timeout=30,
        check=True,
    )
    lines = result.stdout.splitlines()
    if "056-" in file:
        assert "3 passed" in result.stdout
        lines = lines[:1]
    assert lines == expected
    if "059-" in file:
        assert result.stderr.splitlines() == ["WARNING:root:Rejected row 3"] * 3
    else:
        assert not result.stderr
