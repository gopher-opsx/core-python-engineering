"""Deliberately wrong expectation. Run explicitly, outside the passing suite."""

import os
from pathlib import Path
from runpy import run_path
from unittest.mock import patch

price = run_path(str(Path(__file__).parents[1] / "056-automated-testing.py"))["price"]


def test_stale_total():
    with patch.dict(os.environ, PRICE="3"):
        actual = price(2)
        expected = 4  # Deliberate stale expectation for the old rate.
        assert actual == expected
