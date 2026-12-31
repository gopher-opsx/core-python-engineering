import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "file,expected",
    [
        (
            "sections/06-object-oriented-python/031-classes-and-objects.py",
            ["First: 2", "Second: 3"],
        ),
        (
            "sections/06-object-oriented-python/032-attributes-and-methods.py",
            ["Bound: True", "8 kg True"],
        ),
        (
            "sections/06-object-oriented-python/033-encapsulation-properties.py",
            ["Rejected", "Retained: 4"],
        ),
        (
            "sections/06-object-oriented-python/034-inheritance-polymorphism.py",
            [
                "Order: ['Final', 'Signed', 'Dated', 'Base', 'object']",
                "report dated signed",
            ],
        ),
        (
            "sections/06-object-oriented-python/035-composition-interfaces.py",
            ["Quote: 45"],
        ),
        (
            "sections/06-object-oriented-python/036-dataclasses.py",
            ["Initially equal: True", "Shared: False", "Equal now: False"],
        ),
        (
            "sections/06-object-oriented-python/037-professional-oop.py",
            ["Balance: 144"],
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
