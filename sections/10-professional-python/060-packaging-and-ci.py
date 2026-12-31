from pathlib import Path
import tomllib

root = Path(__file__).parents[2] / "capstone/solution"
metadata = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf8"))
entry = metadata["project"]["scripts"]["academy-report"]
module, function = entry.split(":")
target = (root / "src").joinpath(*module.split(".")).with_suffix(".py")
print(entry, target.is_file())
