import subprocess
import sys
from pathlib import Path
import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        (
            "sections/08-typing-errors-debugging/045-type-annotations.py",
            ["33", "6", "missing 0"],
        ),
        (
            "sections/08-typing-errors-debugging/046-advanced-typing.py",
            ["fragile", "42"],
        ),
        (
            "sections/08-typing-errors-debugging/047-pydantic-validation.py",
            ["{'name': 'Ada', 'line': {'units': 2}}", "('line', 'units')"],
        ),
        (
            "sections/08-typing-errors-debugging/048-exception-handling.py",
            ["3", "2 ValueError", "batch closed"],
        ),
        (
            "sections/08-typing-errors-debugging/049-professional-debugging.py",
            ["remaining -3", "over limit True"],
        ),
        (
            "sections/08-typing-errors-debugging/050-application-troubleshooting.py",
            ["mean ZeroDivisionError (values)", "None 0.0 3.0"],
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
