import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        ("sections/07-advanced-python/038-iterators.py", ["3", "[2, 1]", "[]"]),
        (
            "sections/07-advanced-python/039-generators.py",
            ["ready", "read -2", "read 4", "first 4", "read 7", "rest [7]"],
        ),
        ("sections/07-advanced-python/040-decorators.py", ["badge", "[A]", "[  A  ]"]),
        (
            "sections/07-advanced-python/041-context-managers.py",
            ["['reserve', 'desk', 'release', 'cancelled']"],
        ),
        (
            "sections/07-advanced-python/042-python-data-model.py",
            ["False True", "1 hq"],
        ),
        (
            "sections/07-advanced-python/043-descriptors.py",
            ["3", "{'_units': 3, 'units': 99}"],
        ),
        (
            "sections/07-advanced-python/044-metaprogramming.py",
            ["['upper']", "INVOICE"],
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
