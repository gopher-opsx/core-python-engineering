import tomllib
from pathlib import Path

project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
has_dev = "dev" in project["dependency-groups"]
print("Development group:", has_dev)
print("Runtime dependencies:", project["project"]["dependencies"])
