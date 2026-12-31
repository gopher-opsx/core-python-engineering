from pathlib import Path


def solve(root: Path):
    if not root.is_dir():
        return []
    return sorted(
        f.name
        for f in root.iterdir()
        if f.is_file() and f.suffix == ".txt" and f.stat().st_size
    )
