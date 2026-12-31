import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

PROJECT_FILE = Path(__file__).resolve().parents[1] / "pyproject.toml"
RUNTIME = tomllib.loads(PROJECT_FILE.read_text(encoding="utf8"))["project"][
    "dependencies"
]


@pytest.mark.parametrize(
    "file,expected",
    [
        ("sections/01-python-environment/focus/execution.py", ["Due: 48"]),
        (
            "sections/01-python-environment/focus/interpreter.py",
            ["Project environment: True", "Python: 3.14.7"],
        ),
        (
            "sections/01-python-environment/focus/project_state.py",
            [
                "Development group: True",
                f"Runtime dependencies: {RUNTIME}",
            ],
        ),
        ("sections/01-python-environment/focus/capacity.py", ["Seats used: 75.0"]),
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
