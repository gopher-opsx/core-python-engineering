import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).parent.resolve()
with tempfile.TemporaryDirectory() as out:
    raise SystemExit(
        subprocess.call(
            [
                sys.executable,
                "-m",
                "reporting_engine.cli",
                str(root / "sales.csv"),
                str(root / "settings.toml"),
                out,
            ],
            cwd=root / "starter/src",
            timeout=15,
        )
    )
