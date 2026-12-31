"""Keep known lesson diagnostics visible and fail on any baseline drift."""

import json
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
result = subprocess.run(
    [sys.executable, "-m", "pyright", "--outputjson"],
    cwd=here.parent,
    capture_output=True,
    encoding="utf-8",
    check=False,
)
if result.stderr:
    print(result.stderr, file=sys.stderr)
if result.returncode not in (0, 1):
    raise SystemExit(result.returncode)

expected = (here / "pyright-baseline.txt").read_text().splitlines()
actual = []
for item in json.loads(result.stdout)["generalDiagnostics"]:
    file = Path(item["file"])
    line = item["range"]["start"]["line"] + 1
    key = f"{file.name} {line} {item.get('rule', 'unknown')}"
    print(key, item["message"].splitlines()[0])
    actual.append(key)
if sorted(actual) != sorted(expected):
    raise SystemExit("Pyright findings changed. Review additions and resolved entries.")
print(f"Matched {len(expected)} reviewed Pyright findings.")
