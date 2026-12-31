from pathlib import Path
import csv
import json
import sqlite3
import subprocess
import sys
from contextlib import closing
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]


def check(side, folder):
    def invoke(source, config):
        return subprocess.run(
            [
                sys.executable,
                "-m",
                "reporting_engine.cli",
                str(source),
                str(config),
                str(folder),
            ],
            cwd=root / side / "src",
            text=True,
            capture_output=True,
            timeout=15,
        )

    for suffix in ("json", "http", "csv"):
        r = invoke(root / f"sales.{suffix}", root / "settings.toml")
        assert r.returncode == 0, r.stderr
        assert r.stdout.strip() == "{'tea': 5}" and "Rejected row 3" in r.stderr
        assert json.loads((folder / "report.json").read_text()) == {"tea": 5}
        with (folder / "report.csv").open(newline="") as stream:
            assert list(csv.reader(stream)) == [["item", "units"], ["tea", "5"]]
    source = folder / "edge.json"
    source.write_text(
        '[{"item":" A ","units":2},{"item":"a","units":1},{"item":" ","units":3},{"item":"bad","units":true},{"item":"bad","units":2.0}]'
    )
    result = invoke(source, root / "settings.toml")
    assert result.returncode == 0
    assert "Rejected row 3" in result.stderr and "Rejected row 4" in result.stderr
    with closing(sqlite3.connect(folder / "sales.db")) as db:
        assert db.execute("SELECT * FROM totals").fetchall() == [("a", 2)]
    malformed = folder / "broken.csv"
    for data in ("item,units,units\ntea,4,5", "name,count\nx,1", 'item,units\n"tea,2'):
        malformed.write_text(data, encoding="utf8")
        failure = invoke(malformed, root / "settings.toml")
        assert failure.returncode == 1 and "Report failed" in failure.stderr
        with closing(sqlite3.connect(folder / "sales.db")) as db:
            assert db.execute("SELECT * FROM totals").fetchall() == [("a", 2)]
    config = folder / "invalid.toml"
    config.write_text("minimum=0")
    assert invoke(source, config).returncode == 1
    source.write_text("{}")
    assert invoke(source, root / "settings.toml").returncode == 1
    source.write_text("[]")
    assert invoke(source, root / "settings.toml").stdout.strip() == "{}"


def test_report(tmp_path):
    check("solution", tmp_path)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        check("starter", Path(folder))
    print("All checks passed")
