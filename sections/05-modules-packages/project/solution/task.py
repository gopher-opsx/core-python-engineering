import sys


from shop.settings import RATE
from shop.prices import price


def solve(raw: str, rate: int = RATE) -> str:
    pages = int(raw)
    if pages < 0:
        raise ValueError("Negative pages")
    return f"Print {price(pages, rate)} cents"


if __name__ == "__main__":
    try:
        print(solve(sys.argv[1] if len(sys.argv) > 1 else "8"))
    except ValueError:
        print("Invalid pages")
        raise SystemExit(2) from None
