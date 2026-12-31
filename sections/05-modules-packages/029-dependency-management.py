import tomllib
from importlib.metadata import version
from pathlib import Path

lock = tomllib.loads(Path("uv.lock").read_text(encoding="utf-8"))
pinned = next(row["version"] for row in lock["package"] if row["name"] == "pytest")
actual = version("pytest")
print("Match:", actual == pinned)
