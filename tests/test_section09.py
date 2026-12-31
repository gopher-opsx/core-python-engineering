import subprocess
import sys
from pathlib import Path
import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        (
            "sections/09-standard-library/051-files-and-directories.py",
            ["tea True True", "False"],
        ),
        (
            "sections/09-standard-library/052-data-and-configuration.py",
            ['[{"item": "tea"}] 2'],
        ),
        (
            "sections/09-standard-library/053-standard-library-utilities.py",
            ["[('a', 2)] ['a1']", "1970-01-01 5 32"],
        ),
        (
            "sections/09-standard-library/054-subprocess-and-http.py",
            ["2 tea ''", "tea 2", "milk 404"],
        ),
        ("sections/09-standard-library/055-sqlite-database.py", ["[(1,)]"]),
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
