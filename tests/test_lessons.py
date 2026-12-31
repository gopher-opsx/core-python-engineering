"""Run prepared examples in fresh interpreters. No instructor files required."""

import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

PROJECT_FILE = Path(__file__).resolve().parents[1] / "pyproject.toml"
RUNTIME = tomllib.loads(PROJECT_FILE.read_text(encoding="utf8"))["project"][
    "dependencies"
]

ROOT = Path(__file__).resolve().parents[1]
# Small behavioral anchors. Avoid snapshots of paths, bytecode, sets and timestamps.
CASES = {
    1: ("Total: 330.00",),
    2: ("price = 100", "quantity = 3", "total = 300"),
    3: ("Running in virtual environment: True", "Project configuration exists: True"),
    4: (
        "Virtual environment active: True",
        f"Runtime dependencies: {RUNTIME}",
        "Exit code: 0",
    ),
    5: ("CPU utilization: 68.75%", "CPU status: HEALTHY", "Memory status: WARNING"),
    6: ("First equals second: True", "First is second: False", "First is third: True"),
    7: ("Floor division: -4", "Decimal result: 0.3", "NaN equals itself: False"),
    8: ("Every second character: apsre-1", "Reversed: 10-revres-ppa"),
    9: ("Is None: True", "None equals empty string: False"),
    10: ("Floor division: 3", "Overall status                           WARNING"),
    11: ("Shared shallow row: True", "Shared deep row: False"),
    12: (
        "Round-trip successful: True",
        "Invalid packet rejected: Payload length mismatch",
    ),
    13: ("Average CPU utilization: 56.40%", "Highest CPU utilization: 92%"),
    14: ("Average CPU: 56.40%", "Critical servers: 1"),
    15: ("Original API port: 8080",),
    16: (
        "Empty set: set()",
        "Empty braces type: dict",
        "After clear: set()",
        "Remaining drift: []",
        "Final compliant: True",
    ),
    17: ("Actionable events: 9", "Overall status: CRITICAL"),
    18: ("Average CPU: 61.75%", "Total resource alerts: 4"),
    19: ("Total alerts: 2", "Original inventory unchanged: True"),
    20: (
        "CPU utilization: 68.75%",
        "Equal results: True",
        "Servers requiring attention: 3",
    ),
    21: (
        "Keyword-only required after default: Valid syntax",
        "Missing argument: TypeError",
    ),
    22: ("Captured factor: 5", "Average utilization: 82.00%"),
    23: ("After replace_spaces: 'production-api-server'", "Overall status: UNKNOWN"),
    24: ("Factorial of 5: 120", "Error: Factorial requires a non-negative integer"),
    25: (
        "PASS: 80 -> WARNING",
        "PASS: 90 -> CRITICAL",
        "PASS: Input inventory remains unchanged",
        "Verification checks passed: 9",
    ),
}


@pytest.mark.parametrize("number", CASES, ids=lambda n: f"lesson-{n:03}")
def test_lesson(number: int) -> None:
    (script,) = ROOT.glob(f"sections/*/{number:03}-*.py")
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(script.relative_to(ROOT))],
        cwd=ROOT,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        check=False,
        encoding="utf-8",
        timeout=20,
    )
    assert result.returncode == 0, result.stderr
    assert not result.stderr, result.stderr
    output = result.stdout
    lines = output.splitlines()
    for expected in CASES[number]:
        assert expected in lines

    if number == 4:
        assert f"Running Python: {sys.version.split()[0]}" in lines
        assert (
            f"Requested Python: {(ROOT / '.python-version').read_text().strip()}"
            in lines
        )
        assert re.search(r"^Output: uv \d+\.", output, re.M)
    elif number == 6:
        ids = re.findall(r"^(?:Primary|Secondary) identity: (\d+)$", output, re.M)
        assert len(ids) == 2 and ids[0] == ids[1]
    elif number == 14:
        assert re.search(
            r"Too many values: too many values to unpack \(expected 1(?:, got 2)?\)",
            output,
        )
    elif number in (15, 16):
        label = "Invalid key" if number == 15 else "Invalid element"
        assert any(
            line.startswith(label + ":") and "unhashable type: 'list'" in line
            for line in lines
        )
    elif number == 21:
        section = output.split("--- KEYWORD-ONLY PARAMETERS ---")[1].split("---")[0]
        assert "Deploying api to production with 3 replicas" in section
        assert "Invalid call: TypeError" in section
    elif number == 24:
        stats = re.findall(
            r"Cache statistics: CacheInfo\(hits=(\d+), misses=(\d+),", output
        )
        assert stats[:2] == [("8", "11"), ("9", "11")]
        assert (
            "After clearing: CacheInfo(hits=0, misses=0, maxsize=None, currsize=0)"
            in lines
        )
