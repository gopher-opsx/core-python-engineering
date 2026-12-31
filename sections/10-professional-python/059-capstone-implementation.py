from pathlib import Path
from tempfile import TemporaryDirectory
import sys

project = Path(__file__).parents[2] / "capstone"
sys.path.insert(0, str(project / "solution/src"))


def demonstrate():
    from reporting_engine.cli import run

    with TemporaryDirectory() as folder:
        for suffix in ("csv", "json", "http"):
            totals = run(
                project / f"sales.{suffix}", project / "settings.toml", Path(folder)
            )
            print(suffix, totals)


demonstrate()
