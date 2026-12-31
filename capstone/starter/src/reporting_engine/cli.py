import argparse
import csv
import json
import logging
import sqlite3
import tomllib
from pathlib import Path
import httpx
from .core import summarize
from .storage import save


def read(source: Path) -> list[object]:
    if source.suffix == ".csv":
        with source.open(encoding="utf8", newline="") as f:
            reader = csv.DictReader(f, strict=True)
            if reader.fieldnames not in (["item", "units"], ["units", "item"]):
                raise ValueError("expected item and units")
            return list(reader)
    if source.suffix == ".http":

        def route(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, content=source.read_bytes())

        with httpx.Client(
            transport=httpx.MockTransport(route), timeout=3, trust_env=False
        ) as client:
            response = client.get("https://example.invalid/sales")
            response.raise_for_status()
            data = response.json()
    elif source.suffix == ".json":
        data = json.loads(source.read_text(encoding="utf8"))
    else:
        raise ValueError("unknown format")
    if not isinstance(data, list):
        raise ValueError("expected array")
    return data


def run(source: Path, config: Path, out: Path) -> dict[str, int]:
    minimum = tomllib.loads(config.read_text(encoding="utf8"))["minimum"]
    if type(minimum) is not int or minimum < 1:
        raise ValueError("invalid minimum")
    totals = summarize(read(source), minimum)
    out.mkdir(parents=True, exist_ok=True)
    saved = save(out / "sales.db", totals)
    (out / "report.json").write_text(json.dumps(saved), encoding="utf8")
    with (out / "report.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["item", "units"])
        writer.writerows(saved.items())
    return saved


def main() -> int:
    parser = argparse.ArgumentParser()
    for name in ("source", "config", "out"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        print(run(args.source, args.config, args.out))
    except (
        ValueError,
        OSError,
        KeyError,
        sqlite3.Error,
        httpx.HTTPError,
        csv.Error,
        OverflowError,
    ):
        logging.error("Report failed. Check input, configuration and output directory.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
