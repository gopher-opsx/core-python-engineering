from pathlib import Path
import pytest
import os
import sys


def price(n: int) -> int:
    if n < 0:
        raise ValueError("negative quantity")
    return n * int(os.environ.get("PRICE", "2"))


@pytest.mark.parametrize("n,expected", [(0, 0), (2, 6)])
def test_price(n, expected, monkeypatch, tmp_path: Path):
    monkeypatch.setenv("PRICE", "3")
    receipt = tmp_path / "total"
    receipt.write_text(str(price(n)), encoding="utf8")
    assert receipt.read_text(encoding="utf8") == str(expected)


def test_negative():
    with pytest.raises(ValueError, match="negative"):
        price(-1)


if __name__ == "__main__":
    with pytest.MonkeyPatch.context() as patch:
        patch.setenv("PRICE", "3")
        print(price(2))

    root = Path(__file__).resolve().parents[2]
    test_temp = root / ".pytest-tmp-lesson-056"

    sys.exit(
        pytest.main(
            [
                __file__,
                "-q",
                "-o",
                "addopts=",
                "--import-mode=importlib",
                f"--basetemp={test_temp}",
                "-p",
                "no:cacheprovider",
                "--no-header",
                "--no-summary",
            ]
        )
    )
