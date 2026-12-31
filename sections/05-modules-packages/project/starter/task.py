import sys


from shop.settings import RATE
# TODO Import price from shop.prices


# Supplied rejection helper. Decide when to call it.
def reject() -> None:
    raise ValueError("Invalid input")


def solve(raw: str, rate: int = RATE) -> str:
    # TODO Convert, reject negative pages and use the pricing module.
    raise NotImplementedError


if __name__ == "__main__":
    try:
        print(solve(sys.argv[1] if len(sys.argv) > 1 else "8"))
    except ValueError:
        print("Invalid pages")
        raise SystemExit(2) from None
